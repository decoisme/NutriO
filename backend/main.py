"""
NutriO Backend API - Food Recognition with Nutrition Analysis
Using SegFormer for food segmentation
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
import numpy as np
from transformers import SegformerForSemanticSegmentation, SegformerImageProcessor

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
PROCESSOR = None
CLASS_NAMES = []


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
    """Load SegFormer model and nutrition database on startup"""
    global MODEL, MODEL_LOADED, NUTRITION_DB, PROCESSOR, CLASS_NAMES
    
    try:
        models_dir = Path(__file__).parent / "models"
        
        # Load nutrition database
        nutrition_path = models_dir / "nutrition_db.json"
        with open(nutrition_path, 'r', encoding='utf-8') as f:
            NUTRITION_DB = json.load(f)
        logger.info(f"✓ Loaded nutrition database: {len(NUTRITION_DB)} foods")
        
        CLASS_NAMES = list(NUTRITION_DB.keys())
        
        # Load SegFormer model
        model_path = models_dir / "model_foodseg(1).pth"
        
        logger.info("Loading SegFormer model...")
        
        # Create model architecture (SegFormer b0)
        MODEL = SegformerForSemanticSegmentation.from_pretrained(
            "nvidia/mit-b0",
            num_labels=104,  # Model has 104 classes
            ignore_mismatched_sizes=True
        )
        
        # Load weights
        state_dict = torch.load(model_path, map_location='cpu')
        
        # Load state dict with strict=False to handle mismatches
        try:
            MODEL.load_state_dict(state_dict, strict=False)
            logger.info("✓ Loaded model weights (some keys may be missing/unexpected)")
        except Exception as e:
            logger.warning(f"Could not load full state_dict: {e}")
            # Try to load what we can
            model_dict = MODEL.state_dict()
            pretrained_dict = {k: v for k, v in state_dict.items() if k in model_dict}
            model_dict.update(pretrained_dict)
            MODEL.load_state_dict(model_dict)
            logger.info(f"✓ Loaded {len(pretrained_dict)}/{len(state_dict)} parameters")
        
        MODEL.eval()
        
        # Setup processor
        PROCESSOR = SegformerImageProcessor.from_pretrained("nvidia/mit-b0")
        
        MODEL_LOADED = True
        logger.info("✓ Model loaded successfully")
        logger.info(f"  Model classes: 104")
        logger.info(f"  Nutrition DB classes: {len(CLASS_NAMES)}")
        
    except Exception as e:
        logger.error(f"✗ Failed to load model: {e}")
        import traceback
        traceback.print_exc()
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
    Predict food from uploaded image using SegFormer
    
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
        
        # Process image
        inputs = PROCESSOR(images=image, return_tensors="pt")
        
        # Predict
        with torch.no_grad():
            outputs = MODEL(**inputs)
            logits = outputs.logits  # Shape: (batch, num_classes, height, width)
        
        # Get segmentation map
        # Upscale logits to image size
        upsampled_logits = F.interpolate(
            logits,
            size=image.size[::-1],  # (height, width)
            mode='bilinear',
            align_corners=False
        )
        
        # Get predicted class for each pixel
        predicted = upsampled_logits.argmax(dim=1)[0]  # Remove batch dimension
        
        # Find most common class (dominant food in image)
        unique, counts = torch.unique(predicted, return_counts=True)
        
        # Get top class (excluding background if class 0)
        sorted_indices = torch.argsort(counts, descending=True)
        
        # Find first valid food class
        predicted_class_id = None
        confidence_score = 0.0
        
        for idx in sorted_indices:
            class_id = unique[idx].item()
            pixel_count = counts[idx].item()
            
            # Skip background (class 0) if it exists
            if class_id == 0:
                continue
            
            # Map to nutrition DB (simple modulo for now)
            # This is a workaround - ideally you need proper class mapping
            mapped_class_id = class_id % len(CLASS_NAMES)
            
            predicted_class_id = mapped_class_id
            total_pixels = predicted.numel()
            confidence_score = pixel_count / total_pixels
            break
        
        if predicted_class_id is None:
            raise HTTPException(
                status_code=500,
                detail="Could not detect any food in image"
            )
        
        # Get class name
        food_class = CLASS_NAMES[predicted_class_id]
        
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
            "nutrition": nutrition,
            "message": f"Segmentation-based prediction (class {predicted_class_id})"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Run with: uvicorn main:app --reload
# ============================================================================
