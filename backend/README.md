# 🍔 NutriScan Backend API

FastAPI backend untuk food recognition dan nutrition analysis.

## 🏗️ Tech Stack

- **Framework:** FastAPI 0.168.0
- **Server:** Uvicorn
- **Data Validation:** Pydantic
- **HTTP Client:** HTTPX (untuk USDA API)
- **ML Model:** PyTorch (coming soon)

---

## 🚀 Quick Start

### **Local Development**

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env dan isi USDA_API_KEY

# Run server
python -m uvicorn main:app --reload --port 8000

# Server running on http://localhost:8000
```

### **Test API**

```bash
# Health check
curl http://localhost:8000/health

# API docs (Swagger UI)
open http://localhost:8000/docs

# Test nutrition endpoint
curl http://localhost:8000/api/nutrition/apple
```

---

## 📡 API Endpoints

### **Core Endpoints**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API info & status |
| `GET` | `/health` | Health check |
| `GET` | `/docs` | Swagger UI documentation |

### **Food Recognition**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/predict` | Upload image, get food prediction + nutrition |

**Request:**
```bash
curl -X POST http://localhost:8000/api/predict \
  -F "file=@food_image.jpg"
```

**Response:**
```json
{
  "food_name": "pizza",
  "confidence": 0.92,
  "nutrition": {
    "calories": 266,
    "protein": "11g",
    "carbs": "33g",
    "fat": "10g",
    "fiber": "2.5g",
    "serving_size": "100g"
  }
}
```

### **Portion Calibration**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/calibrate` | Adjust nutrition based on portion size |

**Request:**
```json
{
  "food_name": "pizza",
  "reference_object": "credit_card",
  "reference_size_cm": 8.5,
  "food_size_cm": 17.0
}
```

**Response:**
```json
{
  "original_nutrition": {
    "calories": 266,
    "protein": "11g",
    ...
  },
  "adjusted_nutrition": {
    "calories": 1064,
    "protein": "44g",
    ...
  },
  "portion_multiplier": 4.0
}
```

### **Nutrition Lookup**

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/nutrition/{food_name}` | Get nutrition data for a food |

**Example:**
```bash
curl http://localhost:8000/api/nutrition/banana
```

---

## 🌍 Environment Variables

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| `USDA_API_KEY` | USDA FoodData Central API key | Yes | - |

**Get USDA API Key:**
1. Register at [https://fdc.nal.usda.gov/api-key-signup.html](https://fdc.nal.usda.gov/api-key-signup.html)
2. Copy API key
3. Add to `.env` file

---

## 📦 Deployment

### **Render.com (Recommended)**

See detailed guide: [DEPLOYMENT.md](./DEPLOYMENT.md)

**Quick setup:**
1. Push code to GitHub
2. Connect repo to Render
3. Set environment variable: `USDA_API_KEY`
4. Deploy! ✅

**Deployed URL:** `https://nutriscan-api.onrender.com`

---

## 🧪 Testing

### **Manual Testing**

```bash
# Test prediction endpoint (with test image)
curl -X POST http://localhost:8000/api/predict \
  -F "file=@test_images/pizza.jpg"

# Test calibration
curl -X POST http://localhost:8000/api/calibrate \
  -H "Content-Type: application/json" \
  -d '{"food_name":"pizza","reference_object":"card","reference_size_cm":8.5,"food_size_cm":17}'

# Test nutrition lookup
curl http://localhost:8000/api/nutrition/chicken
```

### **Interactive Testing**

1. Start server: `python -m uvicorn main:app --reload`
2. Open browser: `http://localhost:8000/docs`
3. Try endpoints directly from Swagger UI

---

## 🤖 ML Model Integration (Coming Soon)

Currently using **mock predictions** (random food selection).

**After ML training:**
1. Train model dengan Food-101 dataset
2. Save model ke `models/food_classifier.pth`
3. Update `main.py` untuk load model:
   ```python
   MODEL = load_model("models/food_classifier.pth")
   MODEL_LOADED = True
   ```

**Model requirements:**
- Input: Image file (JPG/PNG)
- Output: `{"name": "food_name", "confidence": float}`

---

## 📁 Project Structure

```
backend/
├── main.py                 # FastAPI application
├── requirements.txt        # Python dependencies
├── runtime.txt            # Python version for deployment
├── render.yaml            # Render.com configuration
├── .env                   # Environment variables (gitignored)
├── .env.example          # Example environment variables
├── food_mapping.json     # Food → USDA FDC ID mapping
├── test_usda_api.py      # USDA API test script
├── DEPLOYMENT.md         # Deployment guide
├── USDA-API-GUIDE.md     # USDA API documentation
└── README.md             # This file
```

---

## 🔧 Development

### **Code Style**

- Follow PEP 8
- Use type hints
- Add docstrings to functions

### **Adding New Endpoint**

```python
@app.get("/api/your-endpoint")
async def your_endpoint():
    """Your endpoint description"""
    return {"message": "Hello"}
```

### **Hot Reload**

Server automatically reloads on code changes when using `--reload` flag.

---

## 🐛 Troubleshooting

### **Port already in use**

```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Then restart server
```

### **USDA API quota exceeded**

Free tier: 1000 requests/hour

**Solutions:**
- Use API key (not DEMO_KEY) untuk higher limit
- Implement caching (TODO)
- Fallback ke `food_mapping.json`

### **CORS errors**

Update `ALLOWED_ORIGINS` di `main.py`:
```python
ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "https://your-frontend-url.vercel.app",
]
```

---

## 📚 Resources

- **FastAPI Docs:** https://fastapi.tiangolo.com
- **USDA API:** https://fdc.nal.usda.gov/api-guide.html
- **Render Docs:** https://render.com/docs
- **Food-101 Dataset:** https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/

---

## 👥 Team

- **Frontend Developer:** [Your Name]
- **ML Engineer:** [Teammate Name]

---

## 📄 License

Academic project for BINUS University - COSC6051001

---

**Status:** ✅ Backend Ready | 🔄 ML Model Pending | 🚀 Deployment Ready
