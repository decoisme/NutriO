"""
NutriO Backend API - Food Recognition with Nutrition Analysis
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Dict, List
from pathlib import Path
import logging
import json
import torch
import torch.nn.functional as F
from PIL import Image
import io
import torchvision.transforms as transforms

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="NutriO API",
    description="Food recognition and nutrition analysis API",
    version="2.0.0"
)

# CORS configuration
ALLOWED_ORIGINS = [
    "http://localhost:3000",  # Local development
    "https://*.vercel.app",   # Vercel deployments
    "*",  # Allow all (change in production)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model state
MODEL = None
MODEL_LOADED = False
NUTRITION_DB = {}
TRANSFORM = None


# ============================================================================
# Pydantic Models
# ============================================================================

class NutritionInfo(BaseModel):
    """Nutrition information"""
    display_name: str
    calories_per_100g: float
    protein_per_100g: float
    fat_per_100g: float
    carbs_per_100g: float
    density_g_per_cm3: Optional[float] = None


class PredictionResponse(BaseModel):
    """Response model for food prediction"""
    food_name: str
    confidence: float
    nutrition: Optional[NutritionInfo] = None
    message: Optional[str] = None


# ============================================================================
# Model Loading
# ============================================================================

@app.on_event("startup")
async def load_model():
    """Load model and nutrition database on startup"""
    global MODEL, MODEL_LOADED, NUTRITION_DB, TRANSFORM
    
    try:
        models_dir = Path(__file__).parent / "models"
        
        # Load nutrition database
        nutrition_path = models_dir / "nutrition_db.json"
        with open(nutrition_path, 'r', encoding='utf-8') as f:
            NUTRITION_DB = json.load(f)
        logger.info(f"✓ Loaded nutrition database: {len(NUTRITION_DB)} foods")
        
        # Load PyTorch model
        model_path = models_dir / "model_foodseg(1).pth"
        
        # Load model
        MODEL = torch.load(model_path, map_location='cpu')
        MODEL.eval()
        
        # Setup image transform (adjust based on your model's training)
        TRANSFORM = transforms.Compose([
            transforms.Resize((256, 256)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])
        
        MODEL_LOADED = True
        logger.info("✓ Model loaded successfully")
        
    except Exception as e:
        logger.error(f"✗ Failed to load model: {e}")
        MODEL_LOADED = False


# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "NutriO API",
        "version": "2.0.0",
        "status": "running",
        "model_loaded": MODEL_LOADED,
        "endpoints": {
            "health": "/health",
            "predict": "/api/predict"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": MODEL_LOADED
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
    logger.info(f"Received prediction request: {file.filename}")
    
    if not MODEL_LOADED:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please wait for server to initialize."
        )
    
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read and preprocess image
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')
        
        # Transform image
        image_tensor = TRANSFORM(image).unsqueeze(0)  # Add batch dimension
        
        # Predict
        with torch.no_grad():
            outputs = MODEL(image_tensor)
            probabilities = F.softmax(outputs, dim=1)
            confidence, predicted_idx = torch.max(probabilities, 1)
        
        # Get class name
        predicted_idx = predicted_idx.item()
        confidence_score = confidence.item()
        
        # Get class names from nutrition database
        class_names = list(NUTRITION_DB.keys())
        
        if predicted_idx >= len(class_names):
            raise HTTPException(
                status_code=500,
                detail=f"Invalid prediction index: {predicted_idx}"
            )
        
        food_class = class_names[predicted_idx]
        
        # Get nutrition info
        nutrition_data = NUTRITION_DB[food_class]
        nutrition = NutritionInfo(
            display_name=nutrition_data['display_name'],
            calories_per_100g=nutrition_data['calories_per_100g'],
            protein_per_100g=nutrition_data['protein_per_100g'],
            fat_per_100g=nutrition_data['fat_per_100g'],
            carbs_per_100g=nutrition_data['carbs_per_100g'],
            density_g_per_cm3=nutrition_data.get('density_g_per_cm3')
        )
        
        logger.info(f"Predicted: {food_class} ({confidence_score:.2f})")
        
        return {
            "food_name": nutrition_data['display_name'],
            "confidence": round(confidence_score, 4),
            "nutrition": nutrition
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Run with: uvicorn main:app --reload
# ============================================================================
