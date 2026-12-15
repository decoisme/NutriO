# NutriO

🍽️ **AI-Powered Food Recognition & Nutrition Analysis**

Scan food with your camera, get instant nutrition info powered by deep learning and comprehensive Indonesian (TKPI) + Global (USDA) nutrition databases.

> **Academic Project:** Deep Learning Course (COSC6051001)

---

## ✨ Features

- 🤖 **AI Food Recognition** - Deep learning model for food classification
- 🇮🇩 **Indonesian Food Database** - 1,146 local foods from TKPI research database
- 🌍 **Global Coverage** - USDA FoodData Central for international foods
- 📊 **Detailed Nutrition** - Calories, macros, vitamins, minerals (30+ nutrients)
- 🎯 **Smart Matching** - Fuzzy matching for Indonesian and English food names
- ⚡ **Real-time API** - Fast predictions via REST API

---

## 🚀 Quick Start

### 1. Backend Setup (Python + FastAPI)

```powershell
cd backend

# Install dependencies
pip install -r requirements.txt

# Download TKPI nutrition database
python scripts/download_tkpi.py

# Test TKPI matcher
python tkpi_matcher.py

# Run API server
uvicorn main:app --reload
```

API will be available at `http://localhost:8000`

### 2. Frontend Setup (React + TypeScript)

```powershell
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will open at `http://localhost:3000`

---

## 🎯 TKPI Integration (Indonesian Foods)

**Automatic nutrition lookup from Indonesian food database!**

### Quick Setup

```powershell
cd backend
python scripts/setup_tkpi.py
```

This will:
1. ✅ Download TKPI database (1,380 foods)
2. ✅ Test fuzzy matcher
3. ✅ Verify API integration

### What You Get

- ✅ **1,380 foods** from TKPI + MyFCD databases
- ✅ **30+ nutrients** per food (macros, vitamins, minerals)
- ✅ **Automatic prioritization** - Indonesian foods use TKPI, others use USDA
- ✅ **Fuzzy matching** - "nasi goreng" matches "Nasi" with 90% confidence

**Full guide:** [`backend/TKPI_GUIDE.md`](backend/TKPI_GUIDE.md)

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│          User Uploads Food Image           │
└──────────────────┬──────────────────────────┘
                   ↓
┌─────────────────────────────────────────────┐
│        AI Food Recognition Model            │
│          (Add your model here)              │
└──────────────────┬──────────────────────────┘
                   ↓
┌─────────────────────────────────────────────┐
│          Food Classification                 │
│   e.g., "Rendang" with 92% confidence       │
└──────────────────┬──────────────────────────┘
                   ↓
         ┌─────────┴─────────┐
         ↓                   ↓
┌─────────────────┐  ┌──────────────────┐
│  TKPI Database  │  │   USDA API       │
│  (Indonesian)   │  │   (Global)       │
│  1,146 foods    │  │   7,000+ foods   │
└────────┬────────┘  └────────┬─────────┘
         └─────────┬───────────┘
                   ↓
┌─────────────────────────────────────────────┐
│       Detailed Nutrition Information         │
│   Calories, Protein, Carbs, Fat, Vitamins   │
└─────────────────────────────────────────────┘
```

---

## 📂 Project Structure

```
NutriO/
├── backend/                    # FastAPI Python backend
│   ├── main.py                 # Main API server
│   ├── tkpi_matcher.py         # Indonesian food nutrition matcher
│   ├── ml_explainability.py    # Grad-CAM (placeholder for new model)
│   ├── multi_food_detection.py # Multi-food detection (placeholder)
│   ├── data/                   # TKPI nutrition database (CSV)
│   ├── models/                 # Your trained models go here
│   ├── scripts/                # Setup scripts
│   │   ├── download_tkpi.py    # Download TKPI database
│   │   └── setup_tkpi.py       # Complete TKPI setup
│   └── TKPI_GUIDE.md           # TKPI integration guide
├── frontend/                   # React TypeScript frontend
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── pages/              # Page views
│   │   └── services/           # API services
│   └── public/
├── hf_space/                   # Hugging Face Spaces deployment
└── README.md                   # This file
```

---

## 🔧 Tech Stack

### Backend
- **FastAPI** - High-performance async API
- **PyTorch** - Deep learning framework (ready for your model)
- **TKPI Database** - Indonesian food composition (academic research)
- **USDA API** - Global food nutrition data
- **Pandas** - Data processing
- **Pillow** - Image processing

### Frontend
- **React** - UI framework
- **TypeScript** - Type-safe JavaScript
- **Material-UI** - Component library
- **Axios** - HTTP client

### Model (Bring Your Own)
- Add your trained model to `backend/models/`
- Update `main.py` with model loading code
- Supported: PyTorch, TensorFlow, ONNX, etc.

---

## 🎓 Data Sources

### TKPI (Indonesian Food Composition)
- **Source:** https://github.com/intanypurbasari/food-nutrition
- **Research:** Jatim Melaju 2026 (UNAIR, ITS, UPNVJT)
- **Foods:** 1,146 Indonesian items
- **Nutrients:** 30+ including vitamins, minerals, macros
- **License:** CC0 1.0 (cite original sources)

### USDA FoodData Central
- **Source:** https://fdc.nal.usda.gov/
- **Foods:** 7,000+ international items
- **API Key:** Required (free)
- **License:** Public domain

---

## 🧪 Testing

### Test TKPI Integration

```powershell
cd backend
python tkpi_matcher.py
```

**Expected output:**
```
Query: nasi goreng
  ✓ Match: Nasi (confidence: 0.9)
    Calories: 180.0 kcal

Query: rendang
  ✓ Match: Rendang sapi, masakan (confidence: 0.9)
    Calories: 193.0 kcal
```

### Test API Locally

```powershell
# Start server
cd backend
uvicorn main:app --reload

# Test health endpoint
curl http://localhost:8000/health

# Test prediction
curl -X POST http://localhost:8000/api/predict \
  -F "file=@test_food.jpg"
```

---

## 🌐 Deployment

### Current Deployment

**Backend:** Hugging Face Spaces (Docker)
- URL: https://decoisme-nutrio-api.hf.space
- Status: Running

**Frontend:** Vercel
- Auto-deploy on git push

### Deploy Backend to HF Spaces

```powershell
cd hf_space

# Update code
cp -r ../backend/* .

# Add your model files
cp ../backend/models/your_model.pth models/

# Push to HF
git add .
git commit -m "Update backend"
git push
```

### Deploy Frontend to Vercel

```powershell
cd frontend

# Update API URL in .env
echo "REACT_APP_API_URL=https://decoisme-nutrio-api.hf.space" > .env.production

# Push to GitHub (auto-deploys to Vercel)
git add .
git commit -m "Update API URL"
git push
```

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/api/predict` | POST | Food recognition |
| `/api/calibrate` | POST | Portion calibration |
| `/api/nutrition/{food}` | GET | Nutrition lookup |

**Example request:**
```bash
curl -X POST http://localhost:8000/api/predict \
  -H "Content-Type: multipart/form-data" \
  -F "file=@food_image.jpg"
```

**Example response:**
```json
{
  "food_name": "Rendang",
  "confidence": 0.92,
  "nutrition": {
    "source": "TKPI",
    "source_name": "Indonesian Food Composition Database",
    "is_local_food": true,
    "calories": 193,
    "protein": "22.5g",
    "carbohydrates": "0g",
    "fat": "12.1g",
    ...
  }
}
```

---

## 🛠️ Adding Your Model

### Step 1: Add Model Files

Place your model in `backend/models/`:

```
backend/models/
├── your_model.pth          # Your trained model
├── class_names.json        # List of class names
└── config.json             # Model configuration (optional)
```

### Step 2: Update main.py

Update the `predict_food_real()` function:

```python
def predict_food_real(image_data: bytes) -> Dict:
    """Your model inference code here"""
    
    # Load image
    image = Image.open(io.BytesIO(image_data)).convert('RGB')
    
    # Preprocess
    # ... your preprocessing ...
    
    # Predict
    # ... your model inference ...
    
    return {
        "name": predicted_food_name,
        "confidence": confidence_score
    }
```

### Step 3: Test

```powershell
uvicorn main:app --reload
curl -X POST http://localhost:8000/api/predict -F "file=@test.jpg"
```

---

## 📊 TKPI Matcher Performance

| Metric | Value |
|--------|-------|
| Database size | 1,380 foods |
| Query time | 10-50ms |
| Memory usage | ~5MB |
| Exact match rate | 15-20% |
| Substring match | 60-70% |
| Fuzzy match | 10-15% |

---

## 🤝 Contributing

We welcome contributions!

**Ideas:**
- Improve fuzzy matching algorithm
- Add more Indonesian foods
- Multi-language support (Bahasa Indonesia)
- Portion estimation
- Recipe recommendations

**How to contribute:**
1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📄 License

- **Code:** MIT License
- **TKPI Data:** CC0 1.0 (cite original research)
- **USDA Data:** Public domain

---

## 🙏 Acknowledgments

- **TKPI Database:** Jatim Melaju 2026 Research Team (UNAIR, ITS, UPNVJT)
- **USDA FoodData Central:** U.S. Department of Agriculture
- **Hugging Face:** Free hosting for ML models
- **Vercel:** Free hosting for frontend

---

## 📝 Changelog

### v1.1.0 (Current - Model Agnostic)
- ✅ TKPI Indonesian food database integration
- ✅ USDA API integration
- ✅ Fuzzy matching for food names
- ✅ Ready for any ML model (PyTorch, TensorFlow, ONNX)
- ✅ Deployed on HF Spaces + Vercel

### v1.0.0 (Previous)
- Basic food recognition
- USDA nutrition lookup only

---

Made with ❤️ for healthier eating habits
