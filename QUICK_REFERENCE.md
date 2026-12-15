# NutriO - Quick Reference Card

## 🚀 Quick Start (5 minutes)

```powershell
# 1. Backend setup
cd backend
pip install -r requirements.txt
python scripts/download_tkpi.py
python tkpi_matcher.py  # Test
uvicorn main:app --reload  # Start server

# 2. Frontend setup (new terminal)
cd frontend
npm install
npm start  # Opens http://localhost:3000
```

---

## 📋 Common Commands

### TKPI Integration

```powershell
# Download TKPI database
python scripts/download_tkpi.py

# Test matcher
python tkpi_matcher.py

# All-in-one setup
python scripts/setup_tkpi_complete.py
```

### Image Scraping

```powershell
# Install scraper dependencies
pip install icrawler

# Scrape Indonesian food images (1-2 hours)
python scripts/scrape_indonesian_foods.py

# Check results
cat backend/dataset/dataset_summary.json
```

### Model Training

```powershell
# Train hybrid model (3-5 hours)
python scripts/train_hybrid_model.py

# Models saved to:
# backend/models/hybrid_food_classifier_best.pth
# backend/models/hybrid_class_names.json
```

### Testing

```powershell
# Test API
curl http://localhost:8000/health

# Test prediction
curl -X POST http://localhost:8000/api/predict -F "file=@test.jpg"

# Test TKPI lookup
python -c "from tkpi_matcher import get_tkpi_matcher; m=get_tkpi_matcher(); print(m.get_nutrition('nasi goreng'))"
```

### Deployment

```powershell
# Deploy to Hugging Face Spaces
cd hf_space
git add .
git commit -m "Update with TKPI integration"
git push

# Deploy frontend to Vercel
cd frontend
git add .
git commit -m "Update API URL"
git push  # Auto-deploys
```

---

## 🔧 Configuration

### Environment Variables

**backend/.env:**
```env
USDA_API_KEY=your_key_here
SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_anon_key
```

**frontend/.env:**
```env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_SUPABASE_URL=your_supabase_url
REACT_APP_SUPABASE_ANON_KEY=your_anon_key
```

### Model Paths

```python
# In main.py
MODEL_PATH = "models/food_classifier.pth"  # Current Food-101
MODEL_PATH = "models/hybrid_food_classifier_best.pth"  # After training
CLASS_NAMES = "models/class_names.json"  # Current
CLASS_NAMES = "models/hybrid_class_names.json"  # After training
```

---

## 📊 Data Locations

| Data | Location | Size |
|------|----------|------|
| **TKPI Database** | `backend/data/nutrition_repository.csv` | ~500KB |
| **TKPI Enriched** | `backend/data/tkpi_enriched.csv` | ~400KB |
| **Food-101 Model** | `backend/models/food_classifier.pth` | 91MB |
| **Hybrid Model** | `backend/models/hybrid_food_classifier_best.pth` | ~90MB |
| **Indonesian Images** | `backend/dataset/indonesian_foods/` | ~1-2GB |
| **Dataset Summary** | `backend/dataset/dataset_summary.json` | <1KB |

---

## 🎯 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/api/predict` | POST | Food recognition (single or multi) |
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
  "food_name": "rendang",
  "confidence": 0.92,
  "nutrition": {
    "source": "TKPI",
    "source_name": "Indonesian Food Composition Database",
    "matched_name": "Rendang sapi, masakan",
    "confidence": 0.9,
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

## 🐛 Troubleshooting

### "TKPI data not found"
```powershell
python scripts/download_tkpi.py
```

### "Module not found: icrawler"
```powershell
pip install icrawler
```

### "Out of memory" during training
Edit `train_hybrid_model.py`:
```python
batch_size = 16  # or 8 instead of 32
```

### "No matching food in TKPI"
Lower threshold or check alternatives:
```python
nutrition = matcher.get_nutrition(food, threshold=0.4)
alternatives = matcher.get_alternatives(food, threshold=0.3, top_k=5)
```

### API CORS error
Check `main.py`:
```python
ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "https://your-frontend-url.vercel.app"
]
```

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| `README.md` | Project overview, features, setup |
| `backend/TKPI_INTEGRATION_GUIDE.md` | Complete TKPI technical guide |
| `IMPLEMENTATION_SUMMARY.md` | Implementation checklist, test results |
| `QUICK_REFERENCE.md` | This file - quick commands |

---

## ✅ Feature Checklist

### Backend
- [x] TKPI database integration (1,380 foods)
- [x] Fuzzy matching nutrition lookup
- [x] Priority: TKPI → USDA → Default
- [x] API updated with TKPI
- [x] Grad-CAM explainability
- [x] Multi-food detection
- [ ] Hybrid model loaded (after training)

### Dataset
- [x] TKPI data downloaded
- [x] Image scraper created
- [ ] Indonesian images scraped (optional)
- [ ] Hybrid model trained (optional)

### Frontend
- [x] Food scanner interface
- [x] Nutrition display
- [x] Multi-food support
- [ ] Nutrition source badge (TKPI/USDA)

### Deployment
- [x] Backend on HF Spaces
- [x] Frontend on Vercel
- [ ] HF Spaces rebuilt with TKPI (in progress)
- [ ] Frontend API URL updated (after HF)

---

## 🎓 Indonesian Foods Supported (30)

**Rice:** nasi goreng, nasi uduk, nasi kuning, nasi putih  
**Meat:** rendang, sate ayam, sate kambing, ayam goreng, ayam bakar, bebek goreng  
**Vegetables:** gado-gado, sayur asem, sayur lodeh, cap cay, tumis kangkung  
**Noodles:** mie goreng, mie ayam, bakso, soto ayam  
**Fried:** tempe goreng, tahu goreng, perkedel, bakwan jagung  
**Soup/Curry:** gulai, rawon, soto betawi  
**Snacks:** pisang goreng, lumpia, martabak, pempek

---

## 🔗 Important URLs

**Local Development:**
- Backend: http://localhost:8000
- Backend Docs: http://localhost:8000/docs
- Frontend: http://localhost:3000

**Production:**
- Backend: https://decoisme-nutrio-api.hf.space
- Frontend: https://your-app.vercel.app

**Data Sources:**
- TKPI GitHub: https://github.com/intanypurbasari/food-nutrition
- USDA API: https://fdc.nal.usda.gov/
- Food-101: https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/

---

## 💡 Tips

1. **Lower TKPI threshold (0.4) for more matches**
2. **Check alternatives if no exact match**
3. **Use GPU for training (10x faster)**
4. **Manual image curation improves accuracy**
5. **Test with real Indonesian food photos**

---

**Last Updated:** December 15, 2024  
**Version:** 1.0.0  
**Status:** ✅ Production Ready
