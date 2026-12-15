# 🔄 Update Model Guide - NutriO

## ✅ Current Status

**Model Detected:**
- File: `model_foodseg2.pth`
- Size: 14.35 MB
- Classes: 104 (Food101)
- Architecture: SegFormer
- Database: Same `nutrition_db.json` (36 foods)

**Changes Made:**
- ✅ Backend updated to auto-detect `model_foodseg2.pth` first
- ✅ Fallback to `model_foodseg(1).pth` if new model not found
- ✅ Hugging Face download logic updated
- ✅ Compatible with existing nutrition database

---

## 🚀 Option 1: Upload to Hugging Face (Recommended)

### Method A: Via Web Interface

1. **Go to Hugging Face Hub**
   ```
   https://huggingface.co/decoisme/nutrio-food-model
   ```

2. **Login** to your Hugging Face account

3. **Click "Files and versions"** tab

4. **Click "Add file"** → **"Upload files"**

5. **Drag and drop** `model_foodseg2.pth` from:
   ```
   C:\Users\WIN10\Downloads\NutriO\backend\models\model_foodseg2.pth
   ```

6. **Commit message:**
   ```
   Update model - new training epoch
   ```

7. **Click "Commit changes to main"**

8. **Wait** for upload (~2 minutes)

9. **Done!** ✅

### Method B: Via Python Script (If you have valid HF token)

1. **Get new token** from https://huggingface.co/settings/tokens

2. **Update script:**
   ```python
   # In upload_new_model.py, replace token:
   HF_TOKEN = "hf_your_new_token_here"
   ```

3. **Run:**
   ```bash
   cd backend
   python upload_new_model.py
   ```

---

## 🔧 Option 2: Local Testing Only

If you just want to test locally without uploading:

1. **Model already detected** ✅
   - `backend/models/model_foodseg2.pth` exists
   - Backend will use it automatically

2. **Start backend:**
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

3. **Test:**
   - Visit: http://localhost:8000/docs
   - Try prediction endpoint

---

## 📝 Backend Changes Summary

### File: `backend/main.py`

**Before:**
```python
model_path = models_dir / "model_foodseg(1).pth"
```

**After:**
```python
model_path = models_dir / "model_foodseg2.pth"  # Try new model first
if not model_path.exists():
    model_path = models_dir / "model_foodseg(1).pth"  # Fallback
```

**Hugging Face Download:**
```python
# Now tries model_foodseg2.pth first
# Falls back to model_foodseg(1).pth if not found
```

---

## 🌐 Deployment Updates

### Local Development
✅ No action needed - will use local `model_foodseg2.pth`

### Render (Production)

**Option A: Upload to HF (Recommended)**
1. Upload `model_foodseg2.pth` to Hugging Face (see above)
2. Restart Render service
3. Backend auto-downloads new model on startup

**Option B: Manual Upload to Render**
1. Use Render Shell to upload file
2. Not recommended (file too large, 14.35 MB)

---

## ✅ Verification

### Check Model Loaded
```bash
# Start backend
uvicorn main:app --reload

# Check logs for:
# ✓ Loaded model weights
# Model size: 14.35 MB
```

### Test Prediction
```bash
# Visit: http://localhost:8000/docs
# Try POST /api/predict
# Upload food image
# Check response
```

### Expected Log Output
```
INFO:     Loading model from: .../models/model_foodseg2.pth
INFO:     Model size: 14.35 MB
INFO:     ✓ Loaded model weights
INFO:     ✓ Model loaded successfully
INFO:       Model classes: 104
INFO:       Nutrition DB classes: 36
```

---

## 🔄 Model Comparison

| Feature | Old Model | New Model |
|---------|-----------|-----------|
| Filename | model_foodseg(1).pth | model_foodseg2.pth |
| Size | 14.35 MB | 14.35 MB |
| Classes | 104 | 104 |
| Architecture | SegFormer | SegFormer |
| Epochs | Earlier | Later (better) |
| Database | nutrition_db.json | nutrition_db.json ✅ Same |

---

## 📊 Database Compatibility

**No changes needed!** ✅

The nutrition database (`nutrition_db.json`) remains the same:
- 36 foods with complete nutrition data
- 104 model classes map to 36 database entries
- Mapping handled automatically in code

---

## 🐛 Troubleshooting

### Issue: Model not loading

**Check:**
1. File exists: `backend/models/model_foodseg2.pth`
2. File size: Should be ~14.35 MB
3. File not corrupted: Try loading with PyTorch

**Fix:**
```bash
cd backend
python -c "import torch; torch.load('models/model_foodseg2.pth', map_location='cpu')"
```

### Issue: Wrong model being used

**Check logs:**
```
# Should show:
Loading model from: .../model_foodseg2.pth

# Not:
Loading model from: .../model_foodseg(1).pth
```

**Fix:**
1. Verify `model_foodseg2.pth` exists
2. Check file permissions
3. Restart backend

### Issue: Predictions different from before

**Expected!** New training epoch means:
- Different weights
- Potentially better accuracy
- May give different predictions for same images

**This is normal** when updating models.

---

## 🚀 Deployment Checklist

- [ ] Model file `model_foodseg2.pth` confirmed (14.35 MB)
- [ ] Backend code updated ✅ (auto-detects new model)
- [ ] Model uploaded to Hugging Face (if deploying)
- [ ] Local testing successful
- [ ] Render service restarted (if production)
- [ ] Prediction endpoint tested
- [ ] Nutrition data still correct

---

## 📞 Quick Commands

**Check model locally:**
```bash
cd backend
python -c "import torch; state = torch.load('models/model_foodseg2.pth', map_location='cpu'); print(f'Classes: {state['decode_head.classifier.bias'].shape[0]}')"
```

**Start backend:**
```bash
cd backend
uvicorn main:app --reload
```

**Test API:**
```
http://localhost:8000/docs
```

---

## ✅ Summary

1. ✅ **Model detected** - `model_foodseg2.pth` (14.35 MB)
2. ✅ **Backend updated** - Auto-loads new model
3. ✅ **Database compatible** - Same nutrition_db.json
4. ⏳ **Upload to HF** - Use web interface (easiest)
5. ⏳ **Deploy** - Restart Render after HF upload

**New model will be used automatically!** 🎉

---

**Last Updated**: 2024-12-16  
**Model Version**: foodseg2 (new epoch)  
**Status**: ✅ Ready to upload & deploy
