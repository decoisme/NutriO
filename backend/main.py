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
from ml_explainability import GradCAM, image_to_base64
from multi_food_detection import MultiFoodDetector
from tkpi_matcher import get_tkpi_matcher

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
GRADCAM = None  # For visual explainability
MULTI_DETECTOR = None  # For multi-food detection
TKPI_MATCHER = None  # For Indonesian food nutrition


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
    """
    Fetch nutrition data - prioritizes TKPI (Indonesian) over USDA (Global)
    
    Priority:
    1. TKPI database (Indonesian foods)
    2. USDA API (Global foods)
    3. Default fallback
    """
    global TKPI_MATCHER
    
    try:
        # Initialize TKPI matcher if needed
        if TKPI_MATCHER is None:
            TKPI_MATCHER = get_tkpi_matcher()
        
        # Try TKPI first (Indonesian food database)
        logger.info(f"Searching TKPI for: {food_name}")
        tkpi_nutrition = TKPI_MATCHER.get_nutrition(food_name, threshold=0.5)
        
        if tkpi_nutrition:
            logger.info(f"✓ Found in TKPI: {tkpi_nutrition['matched_name']} (confidence: {tkpi_nutrition['confidence']})")
            
            # Format for frontend compatibility
            return {
                "source": "TKPI",
                "source_name": "Indonesian Food Composition Database",
                "matched_name": tkpi_nutrition['matched_name'],
                "confidence": tkpi_nutrition['confidence'],
                "calories": tkpi_nutrition.get('calories', 0),
                "protein": f"{tkpi_nutrition.get('protein', 0)}g",
                "carbs": f"{tkpi_nutrition.get('carbohydrates', 0)}g",
                "fat": f"{tkpi_nutrition.get('fat', 0)}g",
                "fiber": f"{tkpi_nutrition.get('fiber', 0)}g",
                "calcium": f"{tkpi_nutrition.get('calcium', 0)}mg",
                "iron": f"{tkpi_nutrition.get('iron', 0)}mg",
                "zinc": f"{tkpi_nutrition.get('zinc', 0)}mg",
                "vitamin_a": f"{tkpi_nutrition.get('vitamin_a', 0)}mcg",
                "vitamin_c": f"{tkpi_nutrition.get('vitamin_c', 0)}mg",
                "vitamin_b1": f"{tkpi_nutrition.get('vitamin_b1', 0)}mg",
                "vitamin_b2": f"{tkpi_nutrition.get('vitamin_b2', 0)}mg",
                "vitamin_b6": f"{tkpi_nutrition.get('vitamin_b6', 0)}mg",
                "vitamin_b12": f"{tkpi_nutrition.get('vitamin_b12', 0)}mcg",
                "serving_size": "100g",
                "is_local_food": True
            }
        
        logger.info(f"Not found in TKPI, falling back to USDA")
        
        # Fallback to USDA API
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
                    nutrition = parse_usda_nutrition(data)
                    nutrition['source'] = 'USDA'
                    nutrition['source_name'] = 'USDA FoodData Central'
                    nutrition['is_local_food'] = False
                    return nutrition
        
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
                    nutrition = parse_usda_nutrition(data["foods"][0])
                    nutrition['source'] = 'USDA'
                    nutrition['source_name'] = 'USDA FoodData Central'
                    nutrition['is_local_food'] = False
                    return nutrition
        
        # Last resort: default
        logger.warning(f"No nutrition data found for: {food_name}")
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
        "source": "default",
        "source_name": "Default values",
        "is_local_food": False,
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
    Predict food from uploaded image - automatically handles single or multiple foods
    
    Args:
        file: Image file (JPG, PNG)
    
    Returns:
        PredictionResponse with food name, confidence, and nutrition
        If multiple foods detected with high confidence, returns multi-detection result
    """
    logger.info(f"Received prediction request: {file.filename}, content_type: {file.content_type}")
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read image data
        image_data = await file.read()
        
        # Try multi-detection first if model loaded
        if MODEL_LOADED and MULTI_DETECTOR:
            try:
                from PIL import Image
                import io
                
                image = Image.open(io.BytesIO(image_data)).convert('RGB')
                
                # Detect multiple foods
                detections = MULTI_DETECTOR.detect_multiple_foods(image, max_detections=5)
                
                # If multiple distinct foods detected with good confidence
                if len(detections) >= 2:
                    # Check if detections are distinct (not all same food)
                    unique_foods = set(det['food_name'] for det in detections)
                    
                    if len(unique_foods) >= 2:
                        logger.info(f"Multi-food detected: {len(detections)} items")
                        
                        # Fetch nutrition for each
                        results = []
                        for det in detections:
                            nutrition = await fetch_nutrition_from_usda(det['food_name'])
                            results.append({
                                "food_name": det['food_name'],
                                "confidence": det['confidence'],
                                "nutrition": nutrition,
                                "bounding_box": det['bbox']
                            })
                        
                        # Calculate combined nutrition
                        combined_nutrition = calculate_combined_nutrition([r['nutrition'] for r in results])
                        
                        # Return multi-detection format
                        return {
                            "food_name": f"{len(results)} items detected",
                            "confidence": sum(r['confidence'] for r in results) / len(results),
                            "nutrition": combined_nutrition,
                            "nutrition_per_100g": combined_nutrition,
                            "estimated_portion_g": 150 * len(results),
                            "is_multi_detection": True,
                            "detections": results,
                            "total_items": len(results),
                            "alternatives": None
                        }
            except Exception as e:
                logger.warning(f"Multi-detection failed, falling back to single: {e}")
        
        # Fallback to single food prediction
        if MODEL_LOADED:
            prediction = predict_food_real(image_data)
        else:
            logger.warning("Model not loaded, using mock prediction")
            prediction = predict_food_mock(image_data)
        
        food_name = prediction["name"]
        confidence = prediction["confidence"]
        
        # Fetch nutrition data
        nutrition = await fetch_nutrition_from_usda(food_name)
        
        # Return single detection format
        return {
            "food_name": food_name,
            "confidence": confidence,
            "nutrition": nutrition,
            "nutrition_per_100g": nutrition,
            "estimated_portion_g": 150,
            "is_multi_detection": False,
            "detections": None,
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


@app.post("/api/predict/explain")
async def predict_with_explanation(file: UploadFile = File(...)):
    """
    Predict food with visual explanation (Grad-CAM heatmap)
    
    Args:
        file: Image file
    
    Returns:
        Prediction with heatmap visualization showing model focus areas
    """
    if not MODEL_LOADED or GRADCAM is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Read image
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')
        
        # Preprocess
        image_tensor = MODEL['transform'](image).unsqueeze(0).to(MODEL['device'])
        
        # Predict
        with torch.no_grad():
            outputs = MODEL['model'](image_tensor)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
            confidence, predicted = torch.max(probabilities, 1)
        
        predicted_class = predicted.item()
        confidence_score = confidence.item()
        food_name = MODEL['class_names'][predicted_class].replace('_', ' ').title()
        
        # Generate explanation
        explanation = GRADCAM.generate_explanation(
            image=image,
            image_tensor=image_tensor,
            predicted_class=predicted_class,
            confidence=confidence_score
        )
        
        # Fetch nutrition
        nutrition = await fetch_nutrition_from_usda(food_name)
        
        return {
            "food_name": food_name,
            "confidence": confidence_score,
            "nutrition": nutrition,
            "explanation": explanation
        }
    
    except Exception as e:
        logger.error(f"Explanation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/predict/multi")
async def predict_multiple_foods(file: UploadFile = File(...)):
    """
    Detect multiple food items in a single image
    
    Args:
        file: Image file
    
    Returns:
        List of detected foods with bounding boxes and nutrition for each
    """
    if not MODEL_LOADED or MULTI_DETECTOR is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Read image
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')
        
        # Detect multiple foods
        detections = MULTI_DETECTOR.detect_multiple_foods(image, max_detections=5)
        
        if len(detections) == 0:
            raise HTTPException(status_code=400, detail="No food items detected")
        
        # Create visualization
        annotated_image = MULTI_DETECTOR.visualize_detections(image, detections)
        annotated_base64 = image_to_base64(annotated_image)
        
        # Fetch nutrition for each detection
        results = []
        for det in detections:
            nutrition = await fetch_nutrition_from_usda(det['food_name'])
            results.append({
                "food_name": det['food_name'],
                "confidence": det['confidence'],
                "bounding_box": det['bbox'],
                "nutrition": nutrition
            })
        
        # Calculate combined nutrition
        combined_nutrition = calculate_combined_nutrition([r['nutrition'] for r in results])
        
        return {
            "detections": results,
            "total_items": len(results),
            "combined_nutrition": combined_nutrition,
            "annotated_image": f"data:image/png;base64,{annotated_base64}"
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Multi-detection error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


def calculate_combined_nutrition(nutrition_list: List[Dict]) -> Dict:
    """Calculate combined nutrition from multiple food items"""
    combined = {
        "calories": 0,
        "protein": 0.0,
        "carbs": 0.0,
        "fat": 0.0,
        "fiber": 0.0
    }
    
    for nutrition in nutrition_list:
        combined["calories"] += nutrition.get("calories", 0)
        
        # Parse "10g" format
        for key in ["protein", "carbs", "fat", "fiber"]:
            value_str = nutrition.get(key, "0g")
            try:
                if isinstance(value_str, str) and value_str.endswith("g"):
                    value = float(value_str[:-1])
                else:
                    value = float(value_str)
                combined[key] += value
            except:
                pass
    
    # Format back to strings
    return {
        "calories": round(combined["calories"], 1),
        "protein": f"{round(combined['protein'], 1)}g",
        "carbs": f"{round(combined['carbs'], 1)}g",
        "fat": f"{round(combined['fat'], 1)}g",
        "fiber": f"{round(combined['fiber'], 1)}g",
        "serving_size": "Combined"
    }


# ============================================================================
# Startup Event
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    global MODEL, MODEL_LOADED, GRADCAM, MULTI_DETECTOR
    
    logger.info("Starting NutriO API...")
    
    # First, download model files if not exist
    model_path = os.path.join(os.path.dirname(__file__), "models", "food_classifier.pth")
    class_names_path = os.path.join(os.path.dirname(__file__), "models", "class_names.json")
    
    if not os.path.exists(model_path) or not os.path.exists(class_names_path):
        logger.info("📦 Model files not found, downloading from GitHub Release...")
        try:
            import download_model
            result = download_model.main()
            if result != 0:
                logger.error("❌ Failed to download model files")
        except Exception as e:
            logger.error(f"❌ Error downloading model: {e}")
    
    # Load ML model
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
            
            # Preprocessing transform
            transform = transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
            ])
            
            # Store globally
            MODEL = {
                'model': model,
                'class_names': class_names,
                'device': device,
                'transform': transform
            }
            MODEL_LOADED = True
            
            # Initialize Grad-CAM for explainability
            try:
                GRADCAM = GradCAM(model, model.layer4)
                logger.info("✅ Grad-CAM initialized for visual explanations")
            except Exception as e:
                logger.warning(f"⚠️ Could not initialize Grad-CAM: {e}")
            
            # Initialize Multi-Food Detector
            try:
                MULTI_DETECTOR = MultiFoodDetector(
                    model=model,
                    class_names=class_names,
                    transform=transform,
                    device=device,
                    confidence_threshold=0.6
                )
                logger.info("✅ Multi-food detector initialized")
            except Exception as e:
                logger.warning(f"⚠️ Could not initialize multi-detector: {e}")
            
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
