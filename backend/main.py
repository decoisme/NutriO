"""
NutriO Backend API - Minimal Starter
Simple FastAPI server ready for your ML model
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Dict
import logging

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
MODEL_LOADED = False


# ============================================================================
# Pydantic Models
# ============================================================================

class PredictionResponse(BaseModel):
    """Response model for food prediction"""
    food_name: str
    confidence: float
    message: Optional[str] = None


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
        PredictionResponse with food name and confidence
    """
    logger.info(f"Received prediction request: {file.filename}")
    
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Read image data
        image_data = await file.read()
        
        # TODO: Add your model inference here
        # prediction = your_model.predict(image_data)
        
        # Placeholder response
        return {
            "food_name": "Model Not Loaded",
            "confidence": 0.0,
            "message": "Add your trained model to enable predictions"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# Run with: uvicorn main:app --reload
# ============================================================================
