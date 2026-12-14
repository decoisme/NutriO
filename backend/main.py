"""
NutriO Backend API
FastAPI server untuk food recognition dan nutrition analysis
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Dict, List
import os
import json
import httpx
from dotenv import load_dotenv
import logging
import torch
import torchvision.transforms as transforms
from torchvision import models
from PIL import Image
import io

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="NutriO API",
    description="Food recognition and nutrition analysis API",
    version="1.0.0"
)

# CORS configuration
# Update origins setelah deploy frontend
ALLOWED_ORIGINS = [
    "http://localhost:3000",  # Local development
    "https://nutriscan.vercel.app",  # Production frontend (update with your URL)
    "https://*.vercel.app",  # All Vercel preview deployments
    "*",  # Allow all origins for testing (remove in production)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load food mapping
FOOD_MAPPING_PATH = os.path.join(os.path.dirname(__file__), "food_mapping.json")
try:
    with open(FOOD_MAPPING_PATH, "r") as f:
        FOOD_MAPPING = json.load(f)
    logger.info(f"Loaded {len(FOOD_MAPPING)} food mappings")
except Exception as e:
    logger.warning(f"Could not load food mapping: {e}")
    FOOD_MAPPING = {}

# USDA API configuration
USDA_API_KEY = os.getenv("USDA_API_KEY", "DEMO_KEY")
USDA_BASE_URL = "https://api.nal.usda.gov/fdc/v1"

# Model placeholder (will be loaded after ML training)
MODEL = None
MODEL_LOADED = False


# ============================================================================
# Pydantic Models
# ============================================================================

class PredictionResponse(BaseModel):
    food_name: str
    confidence: float
    nutrition: Dict  # Nutrition data from USDA API
    alternatives: Optional[List[Dict]] = None
    
    # Additional fields for frontend compatibility
    class Config:
        # Allow arbitrary field names
        extra = "allow"


class CalibrationRequest(BaseModel):
    food_name: str
    reference_object: str
    reference_size_cm: float
    food_size_cm: float


class CalibrationResponse(BaseModel):
    original_nutrition: Dict
    adjusted_nutrition: Dict
    portion_multiplier: float


# ============================================================================
# Helper Functions
# ============================================================================

async def fetch_nutrition_from_usda(food_name: str) -> Dict:
    """Fetch nutrition data from USDA API"""
    try:
        # Check if we have mapping
        if food_name.lower() in FOOD_MAPPING:
            fdc_id = FOOD_MAPPING[food_name.lower()]["fdc_id"]
            
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{USDA_BASE_URL}/food/{fdc_id}",
                    params={"api_key": USDA_API_KEY},
                    timeout=10.0
                )
                
                if response.status_code == 200:
                    data = response.json()
                    return parse_usda_nutrition(data)
        
        # Fallback: search by name
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{USDA_BASE_URL}/foods/search",
                params={
                    "api_key": USDA_API_KEY,
                    "query": food_name,
                    "pageSize": 1
                },
                timeout=10.0
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("foods"):
                    return parse_usda_nutrition(data["foods"][0])
        
        return get_default_nutrition()
        
    except Exception as e:
        logger.error(f"Error fetching nutrition: {e}")
        return get_default_nutrition()


def parse_usda_nutrition(usda_data: Dict) -> Dict:
    """Parse USDA API response to our nutrition format"""
    nutrients = {}
    
    if "foodNutrients" in usda_data:
        for nutrient in usda_data["foodNutrients"]:
            name = nutrient.get("nutrientName", "")
            value = nutrient.get("value", 0)
            unit = nutrient.get("unitName", "")
            
            # Map common nutrients
            if "Energy" in name or "Calories" in name:
                nutrients["calories"] = value
            elif "Protein" in name:
                nutrients["protein"] = f"{value}{unit}"
            elif "Carbohydrate" in name:
                nutrients["carbs"] = f"{value}{unit}"
            elif "Total lipid" in name or "Fat" in name:
                nutrients["fat"] = f"{value}{unit}"
            elif "Fiber" in name:
                nutrients["fiber"] = f"{value}{unit}"
    
    return {
        "calories": nutrients.get("calories", 0),
        "protein": nutrients.get("protein", "0g"),
        "carbs": nutrients.get("carbs", "0g"),
        "fat": nutrients.get("fat", "0g"),
        "fiber": nutrients.get("fiber", "0g"),
        "serving_size": "100g"
    }


def get_default_nutrition() -> Dict:
    """Return default nutrition when API fails"""
    return {
        "calories": 0,
        "protein": "0g",
        "carbs": "0g",
        "fat": "0g",
        "fiber": "0g",
        "serving_size": "100g"
    }


def predict_food_real(image_data: bytes) -> Dict:
    """
    Real prediction using trained PyTorch model
    """
    if not MODEL_LOADED or MODEL is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Load image
        image = Image.open(io.BytesIO(image_data)).convert('RGB')
        
        # Preprocess
        transform = MODEL['transform']
        image_tensor = transform(image).unsqueeze(0)  # Add batch dimension
        
        # Predict
        device = MODEL['device']
        model = MODEL['model']
        
        with torch.no_grad():
            image_tensor = image_tensor.to(device)
            outputs = model(image_tensor)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
            confidence, predicted = torch.max(probabilities, 1)
        
        # Get class name
        class_idx = predicted.item()
        class_name = MODEL['class_names'][class_idx]
        confidence_score = confidence.item()
        
        # Clean class name (replace underscores with spaces)
        food_name = class_name.replace('_', ' ').title()
        
        return {
            "name": food_name,
            "confidence": round(confidence_score, 2)
        }
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


def predict_food_mock(image_data: bytes) -> Dict:
    """
    Mock prediction function - fallback when model not loaded
    """
    import random
    
    mock_foods = [
        {"name": "Pizza", "confidence": 0.92},
        {"name": "Burger", "confidence": 0.88},
        {"name": "Salad", "confidence": 0.85},
        {"name": "Rice", "confidence": 0.90},
        {"name": "Apple", "confidence": 0.95},
        {"name": "Banana", "confidence": 0.93},
        {"name": "Chicken", "confidence": 0.87},
        {"name": "Pasta", "confidence": 0.89},
    ]
    
    result = random.choice(mock_foods)
    return result


# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "NutriO API",
        "version": "1.0.0",
        "status": "running",
        "model_loaded": MODEL_LOADED,
        "endpoints": {
            "health": "/health",
            "predict": "/api/predict",
            "calibrate": "/api/calibrate",
            "nutrition": "/api/nutrition/{food_name}"
        }
    }


@app.options("/api/predict")
async def predict_options():
    """Handle CORS preflight for predict endpoint"""
    return {"message": "OK"}


@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring"""
    return {
        "status": "healthy",
        "model_loaded": MODEL_LOADED,
        "usda_api_configured": bool(USDA_API_KEY and USDA_API_KEY != "DEMO_KEY")
    }


@app.post("/api/predict", response_model=PredictionResponse)
async def predict_food(file: UploadFile = File(...)):
    """
    Predict food from uploaded image
    
    Args:
        file: Image file (JPG, PNG)
    
    Returns:
        PredictionResponse with food name, confidence, and nutrition
    """
    logger.info(f"Received prediction request: {file.filename}, content_type: {file.content_type}")
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read image data
        image_data = await file.read()
        
        # Predict food using real model or fallback to mock
        if MODEL_LOADED:
            prediction = predict_food_real(image_data)
        else:
            logger.warning("Model not loaded, using mock prediction")
            prediction = predict_food_mock(image_data)
        
        food_name = prediction["name"]
        confidence = prediction["confidence"]
        
        # Fetch nutrition data
        nutrition = await fetch_nutrition_from_usda(food_name)
        
        # Return response in format expected by frontend
        return {
            "food_name": food_name,
            "confidence": confidence,
            "nutrition": nutrition,
            "nutrition_per_100g": nutrition,  # Frontend expects this field
            "estimated_portion_g": 150,  # Default portion estimate
            "alternatives": None
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/calibrate", response_model=CalibrationResponse)
async def calibrate_portion(request: CalibrationRequest):
    """
    Calibrate nutrition based on portion size using reference object
    
    Args:
        request: CalibrationRequest with food info and measurements
    
    Returns:
        CalibrationResponse with adjusted nutrition
    """
    try:
        # Fetch original nutrition
        nutrition = await fetch_nutrition_from_usda(request.food_name)
        
        # Calculate portion multiplier
        # Assuming reference_size_cm is from calibration object (e.g., credit card = 8.5cm)
        # food_size_cm is estimated food size
        portion_multiplier = (request.food_size_cm / request.reference_size_cm) ** 2
        
        # Adjust nutrition
        adjusted = {}
        for key, value in nutrition.items():
            if key == "serving_size":
                adjusted[key] = value
            elif isinstance(value, (int, float)):
                adjusted[key] = round(value * portion_multiplier, 1)
            elif isinstance(value, str) and value.endswith("g"):
                # Parse "10g" format
                try:
                    num = float(value[:-1])
                    adjusted[key] = f"{round(num * portion_multiplier, 1)}g"
                except:
                    adjusted[key] = value
            else:
                adjusted[key] = value
        
        return CalibrationResponse(
            original_nutrition=nutrition,
            adjusted_nutrition=adjusted,
            portion_multiplier=portion_multiplier
        )
        
    except Exception as e:
        logger.error(f"Calibration error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/nutrition/{food_name}")
async def get_nutrition(food_name: str):
    """
    Get nutrition data for a specific food
    
    Args:
        food_name: Name of the food
    
    Returns:
        Nutrition data dictionary
    """
    try:
        nutrition = await fetch_nutrition_from_usda(food_name)
        return JSONResponse(content=nutrition)
    except Exception as e:
        logger.error(f"Nutrition lookup error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Startup Event
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    global MODEL, MODEL_LOADED
    
    logger.info("Starting NutriO API...")
    
    # Load ML model
    model_path = os.path.join(os.path.dirname(__file__), "models", "food_classifier.pth")
    class_names_path = os.path.join(os.path.dirname(__file__), "models", "class_names.json")
    
    if os.path.exists(model_path) and os.path.exists(class_names_path):
        try:
            # Load class names
            with open(class_names_path, 'r') as f:
                class_names = json.load(f)
            
            # Initialize model architecture
            model = models.resnet50(weights=None)  # Use weights=None instead of pretrained=False
            num_classes = len(class_names)
            model.fc = torch.nn.Linear(model.fc.in_features, num_classes)
            
            # Load trained weights
            device = torch.device("cpu")  # Use CPU on server
            model.load_state_dict(torch.load(model_path, map_location=device))
            model.eval()
            
            # Store globally
            MODEL = {
                'model': model,
                'class_names': class_names,
                'device': device,
                'transform': transforms.Compose([
                    transforms.Resize((224, 224)),
                    transforms.ToTensor(),
                    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
                ])
            }
            MODEL_LOADED = True
            
            logger.info(f"✅ Model loaded successfully! Classes: {num_classes}")
        except Exception as e:
            logger.error(f"❌ Failed to load model: {e}")
            MODEL_LOADED = False
    else:
        logger.warning(f"⚠️ Model files not found, using mock predictions")
        logger.warning(f"   Expected: {model_path}")
    
    logger.info("API ready!")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
