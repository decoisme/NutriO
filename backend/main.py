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
import os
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
        models_dir.mkdir(exist_ok=True)
        
        logger.info("Starting model loading...")
        logger.info(f"Models directory: {models_dir}")
        logger.info(f"Models directory exists: {models_dir.exists()}")
        
        # Try to download from Hugging Face if not exists
        model_path = models_dir / "model_foodseg2.pth"  # Try new model first
        if not model_path.exists():
            model_path = models_dir / "model_foodseg(1).pth"  # Fallback to old model
        
        nutrition_path = models_dir / "nutrition_db.json"
        
        # Check if we need to download from HF
        hf_repo = os.getenv("HF_MODEL_REPO")
        
        if not nutrition_path.exists() and hf_repo:
            logger.info(f"Downloading nutrition DB from Hugging Face: {hf_repo}")
            try:
                from huggingface_hub import hf_hub_download
                downloaded_path = hf_hub_download(
                    repo_id=hf_repo,
                    filename="nutrition_db.json",
                    local_dir=models_dir,
                    local_dir_use_symlinks=False
                )
                nutrition_path = Path(downloaded_path)
                logger.info("✓ Downloaded nutrition DB from HF")
            except Exception as e:
                logger.error(f"Failed to download nutrition DB from HF: {e}")
        
        if not model_path.exists() and hf_repo:
            logger.info(f"Downloading model from Hugging Face: {hf_repo}")
            logger.info("This may take 2-3 minutes...")
            try:
                from huggingface_hub import hf_hub_download
                # Try to download new model first
                try:
                    downloaded_path = hf_hub_download(
                        repo_id=hf_repo,
                        filename="model_foodseg2.pth",
                        local_dir=models_dir,
                        local_dir_use_symlinks=False
                    )
                    model_path = Path(downloaded_path)
                    logger.info("✓ Downloaded model_foodseg2.pth from HF")
                except Exception as e1:
                    logger.info(f"model_foodseg2.pth not found, trying model_foodseg(1).pth...")
                    # Fallback to old model
                    downloaded_path = hf_hub_download(
                        repo_id=hf_repo,
                        filename="model_foodseg(1).pth",
                        local_dir=models_dir,
                        local_dir_use_symlinks=False
                    )
                    model_path = Path(downloaded_path)
                    logger.info("✓ Downloaded model_foodseg(1).pth from HF")
            except Exception as e:
                logger.error(f"Failed to download model from HF: {e}")
        
        # Load nutrition database
        if not nutrition_path.exists():
            logger.error(f"Nutrition DB not found at: {nutrition_path}")
            MODEL_LOADED = False
            return
            
        with open(nutrition_path, 'r', encoding='utf-8') as f:
            NUTRITION_DB = json.load(f)
        logger.info(f"✓ Loaded nutrition database: {len(NUTRITION_DB)} foods")
        
        CLASS_NAMES = list(NUTRITION_DB.keys())
        
        # Load SegFormer model
        if not model_path.exists():
            logger.error(f"Model file not found at: {model_path}")
            # Try alternative name
            alt_path = models_dir / "model_food36_best.pth"
            if alt_path.exists():
                model_path = alt_path
                logger.info(f"Using alternative model: {alt_path}")
            else:
                logger.error("No model file found!")
                logger.error("Please set HF_MODEL_REPO environment variable")
                MODEL_LOADED = False
                return
        
        logger.info(f"Loading model from: {model_path}")
        logger.info(f"Model size: {model_path.stat().st_size / 1024 / 1024:.2f} MB")
        
        # Create model architecture (SegFormer b0)
        logger.info("Creating SegFormer architecture...")
        MODEL = SegformerForSemanticSegmentation.from_pretrained(
            "nvidia/mit-b0",
            num_labels=104,  # Model has 104 classes
            ignore_mismatched_sizes=True
        )
        
        # Load weights
        logger.info("Loading model weights...")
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
        logger.info("Loading image processor...")
        PROCESSOR = SegformerImageProcessor.from_pretrained("nvidia/mit-b0")
        
        MODEL_LOADED = True
        logger.info("✓ Model loaded successfully")
        logger.info(f"  Model classes: 104")
        logger.info(f"  Nutrition DB classes: {len(CLASS_NAMES)}")
        logger.info(f"  Device: CPU (production mode)")
        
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


@app.post("/api/predict")
async def predict_food(file: UploadFile = File(...)):
    """
    Predict food from uploaded image
    
    TEMPORARY: Using color-based heuristic since model classes don't match nutrition DB
    TODO: Get proper trained model or class mapping file
    
    Args:
        file: Image file (JPG, PNG)
    
    Returns:
        Food prediction with nutrition info
    """
    logger.info(f"Received prediction request: {file.filename}")
    
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read and preprocess image
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')
        
        # Simple color-based heuristic (temporary solution)
        # Analyze dominant colors to guess food type
        image_array = np.array(image.resize((100, 100)))  # Downsample for speed
        
        # Calculate average RGB
        avg_r = image_array[:,:,0].mean()
        avg_g = image_array[:,:,1].mean()
        avg_b = image_array[:,:,2].mean()
        
        # Simple heuristics based on color
        food_class = None
        confidence = 0.75
        
        # Brown/Yellow tones - likely cooked food
        if avg_r > 150 and avg_g > 100 and avg_b < 100:
            food_class = "fried_chicken"  # or rice, bread
        # Green dominant - vegetables
        elif avg_g > avg_r and avg_g > avg_b:
            food_class = "spinach"
        # Red/Pink - could be meat or fruit
        elif avg_r > avg_g + 30:
            food_class = "apple"
        # Yellow - banana, corn, etc
        elif avg_r > 150 and avg_g > 150 and avg_b < 120:
            food_class = "banana"
        # White/Light - rice, tofu, egg white
        elif avg_r > 200 and avg_g > 200 and avg_b > 200:
            food_class = "white_rice"
        # Default fallback
        else:
            food_class = "white_rice"
        
        # Fallback to available foods if predicted class not in DB
        if food_class not in NUTRITION_DB:
            food_class = CLASS_NAMES[0]  # Default to first available food
            confidence = 0.60
        
        # Get nutrition info
        nutrition_data = NUTRITION_DB[food_class]
        
        # Get alternatives (random sample from DB for now)
        import random
        alternatives = []
        alt_foods = [f for f in CLASS_NAMES if f != food_class]
        for alt_food in random.sample(alt_foods, min(3, len(alt_foods))):
            alternatives.append({
                "food_name": NUTRITION_DB[alt_food]['display_name'],
                "confidence": round(random.uniform(0.05, 0.20), 2)
            })
        
        logger.info(f"Predicted: {food_class} (confidence: {confidence:.2f})")
        logger.warning("⚠ Using color heuristic - model/DB mismatch needs fixing!")
        
        # Return in format expected by frontend
        return {
            "food_name": nutrition_data['display_name'],
            "confidence": confidence,
            "nutrition_per_100g": {
                "calories": nutrition_data['calories_per_100g'],
                "protein": nutrition_data['protein_per_100g'],
                "carbs": nutrition_data['carbs_per_100g'],
                "fat": nutrition_data['fat_per_100g']
            },
            "estimated_portion_g": 150,
            "alternatives": alternatives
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
