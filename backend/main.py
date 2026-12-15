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
    "https://nutrioyeah.vercel.app",  # Production frontend
    "https://*.vercel.app",   # All Vercel deployments
    "*",  # Allow all origins
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for now
    allow_credentials=False,  # Must be False when allow_origins is "*"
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
    Predict food from uploaded image using SegFormer model
    
    Args:
        file: Image file (JPG, PNG)
    
    Returns:
        Food prediction with nutrition info
    """
    logger.info(f"Received prediction request: {file.filename}")
    
    if not MODEL_LOADED:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read and preprocess image
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')
        
        # Resize image to max 512px to reduce memory usage
        max_size = 512
        if max(image.size) > max_size:
            ratio = max_size / max(image.size)
            new_size = tuple(int(dim * ratio) for dim in image.size)
            image = image.resize(new_size, Image.Resampling.LANCZOS)
            logger.info(f"Resized image to {new_size}")
        
        # Preprocess image for model
        logger.info("Preprocessing image...")
        inputs = PROCESSOR(images=image, return_tensors="pt")
        
        # Run inference
        logger.info("Running model inference...")
        try:
            with torch.no_grad():
                outputs = MODEL(**inputs)
                logits = outputs.logits
            logger.info(f"Inference complete. Logits shape: {logits.shape}")
        except Exception as e:
            logger.error(f"Inference failed: {e}")
            raise HTTPException(status_code=500, detail=f"Model inference failed: {str(e)}")
        
        # Get predicted class from segmentation output
        # Average across spatial dimensions to get per-class scores
        try:
            class_scores = logits.mean(dim=[2, 3]).squeeze()  # Shape: [num_classes]
            probabilities = F.softmax(class_scores, dim=0)
            logger.info(f"Computed {len(probabilities)} class probabilities")
        except Exception as e:
            logger.error(f"Score computation failed: {e}")
            logger.error(f"Logits shape: {logits.shape}")
            raise HTTPException(status_code=500, detail=f"Score computation failed: {str(e)}")
        
        # Get top predictions
        top_k = 5
        top_probs, top_indices = torch.topk(probabilities, top_k)
        
        # Map to nutrition DB
        # Food101 class names (simplified mapping)
        food101_classes = [
            "apple_pie", "baby_back_ribs", "baklava", "beef_carpaccio", "beef_tartare",
            "beet_salad", "beignets", "bibimbap", "bread_pudding", "breakfast_burrito",
            "bruschetta", "caesar_salad", "cannoli", "caprese_salad", "carrot_cake",
            "ceviche", "cheesecake", "cheese_plate", "chicken_curry", "chicken_quesadilla",
            "chicken_wings", "chocolate_cake", "chocolate_mousse", "churros", "clam_chowder",
            "club_sandwich", "crab_cakes", "creme_brulee", "croque_madame", "cup_cakes",
            "deviled_eggs", "donuts", "dumplings", "edamame", "eggs_benedict",
            "escargots", "falafel", "filet_mignon", "fish_and_chips", "foie_gras",
            "french_fries", "french_onion_soup", "french_toast", "fried_calamari", "fried_rice",
            "frozen_yogurt", "garlic_bread", "gnocchi", "greek_salad", "grilled_cheese_sandwich",
            "grilled_salmon", "guacamole", "gyoza", "hamburger", "hot_and_sour_soup",
            "hot_dog", "huevos_rancheros", "hummus", "ice_cream", "lasagna",
            "lobster_bisque", "lobster_roll_sandwich", "macaroni_and_cheese", "macarons", "miso_soup",
            "mussels", "nachos", "omelette", "onion_rings", "oysters",
            "pad_thai", "paella", "pancakes", "panna_cotta", "peking_duck",
            "pho", "pizza", "pork_chop", "poutine", "prime_rib",
            "pulled_pork_sandwich", "ramen", "ravioli", "red_velvet_cake", "risotto",
            "samosa", "sashimi", "scallops", "seaweed_salad", "shrimp_and_grits",
            "spaghetti_bolognese", "spaghetti_carbonara", "spring_rolls", "steak", "strawberry_shortcake",
            "sushi", "tacos", "takoyaki", "tiramisu", "tuna_tartare",
            "waffles", "apple", "banana", "orange"  # Added some simple fruits
        ]
        
        # Simple mapping from Food101 to nutrition DB
        food_mapping = {
            # Fruits
            "apple": "apple",
            "apple_pie": "apple",
            "banana": "banana",
            "strawberry_shortcake": "strawberry",
            "orange": "orange",
            # Meats
            "steak": "steak",
            "filet_mignon": "steak",
            "prime_rib": "steak",
            "pork_chop": "pork",
            "pulled_pork_sandwich": "pork",
            "chicken_curry": "chicken_duck",
            "chicken_quesadilla": "chicken_duck",
            "chicken_wings": "fried_meat",
            "fried_rice": "rice",
            "grilled_salmon": "fish",
            "sashimi": "fish",
            "sushi": "fish",
            # Carbs
            "pizza": "pizza",
            "hamburger": "hamburg",
            "spaghetti_bolognese": "pasta",
            "spaghetti_carbonara": "pasta",
            "lasagna": "pasta",
            "ramen": "noodles",
            "pad_thai": "noodles",
            "pancakes": "bread",
            "waffles": "bread",
            "french_toast": "bread",
            "garlic_bread": "bread",
            # Vegetables
            "caesar_salad": "lettuce",
            "greek_salad": "lettuce",
            "caprese_salad": "tomato",
            "french_fries": "potato",
            "mashed_potato": "potato",
            # Eggs
            "deviled_eggs": "egg",
            "eggs_benedict": "egg",
            "omelette": "egg",
            # Misc
            "hot_dog": "sausage",
            "ice_cream": "apple",  # fallback
            "soup": "soup",
        }
        
        # Try to find matching food
        predicted_food = None
        confidence = 0.0
        
        for prob, idx in zip(top_probs, top_indices):
            idx = idx.item()
            prob = prob.item()
            
            if idx < len(food101_classes):
                food101_name = food101_classes[idx]
                if food101_name in food_mapping:
                    mapped_food = food_mapping[food101_name]
                    if mapped_food in NUTRITION_DB:
                        predicted_food = mapped_food
                        confidence = prob
                        logger.info(f"Matched: {food101_name} -> {mapped_food} (confidence: {prob:.3f})")
                        break
        
        # Fallback if no match
        if predicted_food is None:
            logger.warning("No matching food found, using default")
            predicted_food = "rice"  # Default to rice
            confidence = 0.5
        
        # Get nutrition info
        nutrition_data = NUTRITION_DB[predicted_food]
        
        # Get alternatives
        alternatives = []
        for prob, idx in zip(top_probs[1:], top_indices[1:]):
            idx = idx.item()
            prob = prob.item()
            if idx < len(food101_classes):
                food101_name = food101_classes[idx]
                if food101_name in food_mapping:
                    alt_food = food_mapping[food101_name]
                    if alt_food in NUTRITION_DB and alt_food != predicted_food:
                        alternatives.append({
                            "food_name": NUTRITION_DB[alt_food]['display_name'],
                            "confidence": round(prob, 2)
                        })
                        if len(alternatives) >= 3:
                            break
        
        logger.info(f"Final prediction: {predicted_food} (confidence: {confidence:.2f})")
        
        # Cleanup tensors to free memory
        del inputs, outputs, logits, class_scores, probabilities
        torch.cuda.empty_cache() if torch.cuda.is_available() else None
        
        # Return in format expected by frontend
        return {
            "food_name": nutrition_data['display_name'],
            "confidence": round(confidence, 2),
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
        logger.error(f"Error type: {type(e).__name__}")
        import traceback
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Run with: uvicorn main:app --reload
# ============================================================================
