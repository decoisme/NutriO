# NutriO Backend

Minimal FastAPI backend ready for your ML model.

## Quick Start

```powershell
# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload
```

Server will be available at: `http://localhost:8000`

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/api/predict` | POST | Food prediction (placeholder) |

## Adding Your Model

### 1. Place Model Files

```
backend/models/
├── your_model.pth          # Your trained model
└── class_names.json        # List of class names
```

### 2. Install ML Framework

Uncomment in `requirements.txt`:
```
torch==2.1.0
# or
tensorflow==2.15.0
# or
onnxruntime==1.16.0
```

### 3. Update main.py

Implement prediction in `/api/predict` endpoint:

```python
@app.post("/api/predict")
async def predict_food(file: UploadFile = File(...)):
    # Read image
    image_data = await file.read()
    
    # Your model inference
    prediction = your_model.predict(image_data)
    
    return {
        "food_name": prediction["name"],
        "confidence": prediction["confidence"]
    }
```

## Testing

```powershell
# Test health endpoint
curl http://localhost:8000/health

# Test prediction
curl -X POST http://localhost:8000/api/predict -F "file=@test.jpg"
```

## Project Structure

```
backend/
├── main.py              # Main API server
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .gitignore          # Git ignore rules
└── models/             # Place your model files here
    └── .gitkeep
```
