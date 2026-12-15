# Testing Guide - SegFormer Model

## ⚠️ Important Discovery

Your model `model_foodseg(1).pth` is a **SegFormer semantic segmentation model**, not a simple classification model.

**Model Details:**
- Architecture: SegFormer (Transformer-based)
- Purpose: Food segmentation (pixel-level)
- Output classes: 104
- Nutrition DB classes: 36

**Mismatch:** Model has 104 classes but nutrition_db.json only has 36 foods.

## 🔧 Installation Required

```powershell
cd backend

# Install transformers library
pip install transformers==4.35.0

# Install other dependencies
pip install -r requirements.txt
```

## 🧪 Testing Steps

### 1. Check Installation

```powershell
python -c "import transformers; print(f'transformers: {transformers.__version__}')"
python -c "import torch; print(f'torch: {torch.__version__}')"
```

### 2. Start Server

```powershell
uvicorn main:app --reload
```

**Expected output:**
```
INFO:     Started server process
INFO:main:✓ Loaded nutrition database: 36 foods
INFO:main:Loading SegFormer model...
INFO:main:✓ Loaded model weights
INFO:main:✓ Model loaded successfully
INFO:main:  Model classes: 104
INFO:main:  Nutrition DB classes: 36
INFO:     Application startup complete.
```

### 3. Test Health Endpoint

```powershell
curl http://localhost:8000/health
```

**Expected:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### 4. Test Prediction

```powershell
curl -X POST http://localhost:8000/api/predict -F "file=@test_food.jpg"
```

**Expected:**
```json
{
  "food_name": "Telur (Egg, hard-boiled)",
  "confidence": 0.8532,
  "nutrition": {
    "display_name": "Telur (Egg, hard-boiled)",
    "calories_per_100g": 155.0,
    "protein_per_100g": 12.58,
    "fat_per_100g": 10.61,
    "carbs_per_100g": 1.12,
    "density_g_per_cm3": 1.03
  },
  "message": "Segmentation-based prediction (class 15)"
}
```

## 🎯 How It Works

### Segmentation to Classification

1. **Input:** Food image
2. **SegFormer:** Predicts class for each pixel
3. **Aggregation:** Count pixels per class
4. **Dominant Class:** Most common class wins
5. **Mapping:** Map 104 classes → 36 nutrition classes (modulo)
6. **Lookup:** Get nutrition from database
7. **Response:** Return food + nutrition info

### Class Mapping

Since model has 104 classes but nutrition DB has 36:

```python
mapped_class_id = predicted_class_id % 36
```

**Note:** This is a temporary workaround. For production, you need:
- Proper class mapping file (104 → 36)
- Or nutrition DB with all 104 classes
- Or retrain model with 36 classes

## ⚠️ Known Issues

### Issue 1: Class Mismatch
- **Problem:** 104 model classes vs 36 nutrition classes
- **Current Solution:** Modulo mapping (temporary)
- **Proper Solution:** Create class_mapping.json

### Issue 2: Segmentation vs Classification
- **Problem:** Model designed for segmentation, not classification
- **Current Solution:** Use dominant class from segmentation
- **Proper Solution:** 
  - Use classification model, OR
  - Add class_mapping.json for proper 104→36 mapping

### Issue 3: Confidence Score
- **Problem:** Confidence = pixel coverage, not prediction certainty
- **Current Solution:** Use pixel ratio as proxy
- **Limitation:** May not reflect true confidence

## 📊 Testing Checklist

- [ ] transformers library installed
- [ ] Server starts without errors
- [ ] Health endpoint returns `model_loaded: true`
- [ ] Prediction endpoint accepts images
- [ ] Returns valid JSON response
- [ ] Nutrition data matches expected format
- [ ] Test with multiple food images
- [ ] Check different food types
- [ ] Verify confidence scores are reasonable

## 🐛 Troubleshooting

### "transformers not installed"
```powershell
pip install transformers==4.35.0
```

### "Model not loaded"
- Check if `model_foodseg(1).pth` exists in `backend/models/`
- Check server startup logs
- Ensure internet connection (downloads SegFormer architecture)

### "Could not detect any food"
- Image might be too low quality
- Background might dominate the image
- Try with clearer food photos

### "Out of memory"
- SegFormer is memory-intensive
- Try smaller images
- Use CPU inference (already default)

## 📝 Next Steps

### Short-term (For Testing)
1. ✅ Install transformers
2. ✅ Test server startup
3. ✅ Test with sample images
4. ✅ Verify responses

### Medium-term (For Production)
1. Create `class_mapping.json` (104 → 36 mapping)
2. Update nutrition_db.json with all 104 classes
3. Add proper confidence calculation
4. Implement batch processing
5. Add image caching

### Long-term (Optimization)
1. Consider using classification model instead
2. Fine-tune SegFormer for 36 classes
3. Add GPU support
4. Implement model quantization
5. Add monitoring/analytics

## 📚 Resources

**SegFormer:**
- Paper: https://arxiv.org/abs/2105.15203
- Hugging Face: https://huggingface.co/nvidia/mit-b0

**Model Architecture:**
- Base: SegFormer-B0 (smallest variant)
- Params: ~3.7M
- Input: Any size (auto-scaled)
- Output: Segmentation map (H×W)

## ✅ Status

- ✅ Model analysis complete
- ✅ Code updated for SegFormer
- ✅ Workaround for class mismatch
- ⏳ Needs transformers installation
- ⏳ Needs testing with real images
- ⏳ Needs proper class mapping

**Ready for installation & testing!**
