# NutriO

🍽️ **AI-Powered Food Recognition & Nutrition Analysis**

Scan food with your camera, get instant nutrition info powered by deep learning.

> **Academic Project:** Deep Learning Course (COSC6051001)

---

## 🚀 Quick Start

### Backend (FastAPI)

```powershell
cd backend

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload
```

API: `http://localhost:8000`

### Frontend (React + TypeScript)

```powershell
cd frontend

# Install dependencies
npm install

# Start development
npm start
```

App: `http://localhost:3000`

---

## 📂 Project Structure

```
NutriO/
├── backend/                    # FastAPI backend
│   ├── main.py                 # API server (minimal starter)
│   ├── requirements.txt        # Dependencies
│   ├── .env.example            # Environment template
│   ├── models/                 # Place your model here
│   │   └── .gitkeep
│   └── README.md               # Backend documentation
├── frontend/                   # React TypeScript frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   └── public/
└── README.md                   # This file
```

---

## 🎯 Adding Your Model

### 1. Place Model Files

```
backend/models/
├── your_model.pth              # Trained model
└── class_names.json            # Class names
```

### 2. Install ML Framework

Edit `backend/requirements.txt`, uncomment:

```
torch==2.1.0
# or
tensorflow==2.15.0
# or
onnxruntime==1.16.0
```

Then:
```powershell
pip install -r requirements.txt
```

### 3. Update main.py

Implement in `backend/main.py`:

```python
# Add at top
import torch
from PIL import Image
import io

# Global model variable
MODEL = None

@app.on_event("startup")
async def load_model():
    """Load model on startup"""
    global MODEL, MODEL_LOADED
    
    model_path = Path(__file__).parent / "models" / "your_model.pth"
    
    # Load your model
    MODEL = torch.load(model_path)
    MODEL.eval()
    MODEL_LOADED = True
    
    logger.info("✓ Model loaded")

@app.post("/api/predict")
async def predict_food(file: UploadFile = File(...)):
    """Predict food"""
    
    # Read image
    image_data = await file.read()
    image = Image.open(io.BytesIO(image_data))
    
    # Preprocess
    # transformed = your_preprocess(image)
    
    # Predict
    # with torch.no_grad():
    #     output = MODEL(transformed)
    
    # Return
    return {
        "food_name": "Predicted Food",
        "confidence": 0.95
    }
```

### 4. Test

```powershell
uvicorn main:app --reload
curl -X POST http://localhost:8000/api/predict -F "file=@test.jpg"
```

---

## 🔧 Tech Stack

**Backend:**
- FastAPI - Web framework
- Uvicorn - ASGI server
- Pillow - Image processing
- PyTorch/TensorFlow/ONNX - ML framework (your choice)

**Frontend:**
- React - UI framework
- TypeScript - Type safety
- Material-UI - Components
- Axios - HTTP client

---

## 🧪 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/api/predict` | POST | Food prediction |

**Example:**

```bash
curl -X POST http://localhost:8000/api/predict \
  -F "file=@food_image.jpg"
```

**Response:**

```json
{
  "food_name": "Pizza",
  "confidence": 0.95
}
```

---

## 📚 Documentation

- **Backend:** See `backend/README.md`
- **Frontend:** See `frontend/README.md`

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📄 License

MIT License

---

## 📝 Changelog

### v2.0.0 (Current - Minimal Starter)
- ✅ Minimal backend structure
- ✅ Ready for any ML model
- ✅ Simple FastAPI endpoints
- ✅ React frontend

### v1.0.0 (Previous)
- Food recognition with pre-trained model
- TKPI/USDA integration

---

Made with ❤️ for healthier eating habits
