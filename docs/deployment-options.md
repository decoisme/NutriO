# NutriO Deployment Options

## Problem: Render Free Tier OOM

**Issue:** Model loading requires ~1-2GB RAM but Render Free tier only has 512MB.

```
==> Out of memory (used over 512Mi)
```

---

## Solution Options

### ✅ **Option 1: Hugging Face Spaces (RECOMMENDED)**

**Pros:**
- ✅ **FREE** with 2GB RAM
- ✅ GPU inference available (T4 small)
- ✅ Auto model hosting
- ✅ Built-in Gradio/Streamlit support

**Steps:**
1. Create Hugging Face account
2. Create new Space (Gradio SDK)
3. Upload model files to Space
4. Deploy FastAPI backend there
5. Point frontend to HF Space URL

**Cost:** $0/month

**Setup time:** ~15 minutes

---

### 💰 **Option 2: Upgrade Render Plan**

**Plans:**
- Starter: $7/month, 512MB RAM (still not enough)
- Standard: $25/month, 2GB RAM ✅ (sufficient)

**Pros:**
- Same deployment flow
- Keep current setup

**Cons:**
- Monthly cost
- Overkill for academic project

---

### 🚀 **Option 3: Google Cloud Run**

**Pros:**
- Free tier: 2GB RAM, 180,000 requests/month
- Scales to zero (no cost when idle)
- Fast cold start

**Cons:**
- More complex setup (Docker)
- Cold start latency (~10-15s)

**Cost:** Free tier sufficient for most use

---

### 📦 **Option 4: Model Quantization**

Compress model 91MB → 23MB using INT8 quantization.

**Pros:**
- Smaller model size
- Faster inference
- Lower memory usage (~400MB total)

**Cons:**
- ~2-5% accuracy drop
- Still might hit 512MB limit
- Need to quantize locally first

**Steps:**
```bash
# 1. Local: Quantize model
cd backend
python quantize_model.py

# 2. Upload quantized model to GitHub Release
# Replace food_classifier.pth with food_classifier_quantized.pth

# 3. Update main.py to use quantized model
```

---

### 🔧 **Option 5: Lightweight Model (MobileNetV2)**

Retrain with smaller architecture.

**Model comparison:**
| Model | Size | RAM Usage | Accuracy | Speed |
|-------|------|-----------|----------|-------|
| ResNet50 | 91MB | ~1.5GB | 74% | Slow |
| MobileNetV2 | 14MB | ~400MB | 68% | Fast |

**Pros:**
- Fits in 512MB
- Faster inference
- Easier deployment

**Cons:**
- Need to retrain
- Lower accuracy
- Less features extraction

---

## 💡 Recommended Path for Academic Project

### **Short-term: Hugging Face Spaces**
1. Create HF Space for backend
2. Deploy frontend to Vercel (keep as is)
3. Update frontend API URL to HF Space

**Result:** Fully free deployment, 2GB RAM, works perfectly

### **Demo video:**
If needed for presentation, run locally:
```bash
# Backend
cd backend
python -m uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm start
```

Record demo on local → no deployment issues!

---

## Step-by-Step: Deploy to Hugging Face Spaces

### 1. Create Space

1. Go to https://huggingface.co/new-space
2. Name: `nutrio-api`
3. SDK: **Gradio**
4. Hardware: **CPU Basic (free)**
5. Create Space

### 2. Upload Files

Create `app.py` in Space:

```python
import gradio as gr
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import uvicorn

# Import your existing main.py logic
from main import app as fastapi_app

# Gradio interface (optional, for testing)
def predict_image(image):
    # Test interface
    return "Model loaded!"

iface = gr.Interface(
    fn=predict_image,
    inputs=gr.Image(type="pil"),
    outputs="text",
    title="NutriO API"
)

# Mount FastAPI app
app = gr.mount_gradio_app(fastapi_app, iface, path="/")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)
```

### 3. Upload Model Files

Upload to Space files:
- `food_classifier.pth` (91MB)
- `class_names.json`
- `requirements.txt`
- `main.py`
- All other backend files

### 4. Update Frontend

In `frontend/.env`:
```
REACT_APP_API_URL=https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api
```

### 5. Deploy

Space auto-deploys on file upload!

---

## Alternative: Local Demo Only

If deployment too complex for academic timeline:

1. **Keep code on GitHub** (shows work)
2. **Record demo video** running locally
3. **Write deployment plan** in docs
4. **Present locally** during defense

This is acceptable for academic projects where deployment is "nice to have" not "must have".

---

## Cost Comparison

| Option | Setup Time | Monthly Cost | RAM | Speed |
|--------|------------|--------------|-----|-------|
| HF Spaces | 15 min | $0 | 2GB | Medium |
| Render Standard | 0 min | $25 | 2GB | Fast |
| Cloud Run | 1 hour | $0 | 2GB | Fast |
| Local Only | 0 min | $0 | Unlimited | Instant |

---

## Decision Matrix

**Choose Hugging Face if:**
- ✅ Want free deployment
- ✅ Have 15 minutes to setup
- ✅ Need actual production URL

**Choose Render Upgrade if:**
- ✅ Have budget
- ✅ Want minimal changes
- ✅ Need production stability

**Choose Local Demo if:**
- ✅ Tight deadline
- ✅ Academic presentation only
- ✅ Budget = $0

---

## Next Steps

1. **Decision:** Which option fits your needs?
2. **Timeline:** When is project due?
3. **Budget:** Any budget for hosting?
4. **Requirement:** Must be deployed or demo OK?

Let me know and I'll help implement your chosen solution!
