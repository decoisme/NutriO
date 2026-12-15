# Model Deployment Solutions (Large Model Problem)

## Problem
Render/Vercel/Railway have file size limits:
- Render Free: 512 MB total
- Vercel: 250 MB function size
- Railway: 1 GB (but slow builds)

Your model is likely 90-150 MB which causes deployment issues.

---

## Solution 1: Model Compression ⭐ RECOMMENDED

### A. Quantization (FP32 → FP16)
Reduces size by ~50% with minimal accuracy loss.

```bash
python compress_model.py
```

**Before:** 150 MB → **After:** ~75 MB

### B. Pruning
Remove unnecessary weights.

```python
import torch.nn.utils.prune as prune

# Prune 30% of weights
prune.l1_unstructured(model.conv1, name='weight', amount=0.3)
```

**Result:** 30-50% size reduction

### C. Knowledge Distillation
Train smaller "student" model from larger "teacher" model.

---

## Solution 2: External Model Storage 🌐

Upload model to cloud, download on startup.

### A. Google Drive (Free, Unlimited)

**Setup:**
1. Upload model to Google Drive
2. Share → Get link → Copy ID
3. Set environment variable:
   ```bash
   GDRIVE_MODEL_ID=your_file_id_here
   ```

4. Add to main.py startup:
   ```python
   from download_model import download_from_google_drive
   
   @app.on_event("startup")
   async def startup():
       download_from_google_drive(os.getenv('GDRIVE_MODEL_ID'), 'models/model.pth')
       load_model()
   ```

### B. Hugging Face Hub (Best for ML models)

**Setup:**
1. Create account: huggingface.co
2. Create model repo
3. Upload:
   ```bash
   pip install huggingface_hub
   huggingface-cli login
   huggingface-cli upload username/nutrio-model models/model.pth
   ```

4. Download in code:
   ```python
   from huggingface_hub import hf_hub_download
   
   model_path = hf_hub_download(
       repo_id="username/nutrio-model",
       filename="model.pth"
   )
   ```

### C. Dropbox / S3 / Azure Blob

Similar approach with direct download URL.

---

## Solution 3: Smaller Model Architecture 📦

Switch to lighter models:

| Model | Size | Speed | Accuracy |
|-------|------|-------|----------|
| EfficientNet-B0 | 20 MB | Fast | High |
| MobileNetV3 | 15 MB | Very Fast | Good |
| SqueezeNet | 5 MB | Very Fast | Medium |
| SegFormer-B0 | 150 MB | Medium | Very High |

### Recommended: EfficientNet-B0

```python
import timm

model = timm.create_model(
    'efficientnet_b0',
    pretrained=True,
    num_classes=36
)

# Fine-tune on your data
# Final size: ~20 MB (7x smaller than SegFormer)
```

---

## Solution 4: Serverless with External Inference 🚀

### A. Use Hugging Face Inference API

Upload model → Use API endpoint (no deployment needed!)

```python
import requests

API_URL = "https://api-inference.huggingface.co/models/username/nutrio-model"
headers = {"Authorization": f"Bearer {HF_TOKEN}"}

def predict(image_bytes):
    response = requests.post(API_URL, headers=headers, data=image_bytes)
    return response.json()
```

**Pros:**
- ✅ No model on your server
- ✅ Free tier: 30k requests/month
- ✅ GPU inference (faster)

**Cons:**
- ❌ Cold start (first request slow)
- ❌ Requires internet

### B. Replicate.com

Similar to HF Inference, easier setup.

---

## Solution 5: Split Backend (Hybrid) 🔀

### Architecture:

```
Frontend (Vercel)
    ↓
API Gateway (Render - small FastAPI)
    ↓
ML Service (Separate large instance)
```

**Small API (Render Free):**
- Routes
- Validation
- Database
- Size: ~50 MB

**ML Service (Render Paid / Railway):**
- Model inference only
- Size: 500 MB+
- Or use Google Cloud Run / AWS Lambda

---

## Recommended Approach for Academic Project

### For Demo / Testing:
**Solution 2B (Hugging Face Hub)**
- Upload model once
- Download on startup
- Free, reliable

### For Production:
**Solution 3 (EfficientNet-B0)**
- Smaller, faster
- Fits in free tier
- Good accuracy

### For Presentation:
**Solution 4A (HF Inference API)**
- Zero deployment complexity
- Just show API working
- Focus on frontend/features

---

## Implementation Steps

### Quick Fix (5 minutes):

1. **Compress current model:**
   ```bash
   python compress_model.py
   ```

2. **Try deploying compressed version**

### Medium Solution (30 minutes):

1. **Upload to Hugging Face:**
   ```bash
   huggingface-cli upload username/nutrio-model models/model.pth
   ```

2. **Update main.py:**
   ```python
   from huggingface_hub import hf_hub_download
   
   @app.on_event("startup")
   async def startup():
       model_path = hf_hub_download("username/nutrio-model", "model.pth")
       load_model(model_path)
   ```

3. **Deploy to Render** (model downloads on first run)

### Best Solution (2-3 hours):

1. **Train EfficientNet-B0:**
   ```bash
   python train_classification.py  # Already created
   ```

2. **Model will be ~20 MB** (fits everywhere)

3. **Deploy normally**

---

## Decision Matrix

| Solution | Setup Time | Cost | Size | Speed | Best For |
|----------|------------|------|------|-------|----------|
| Compression | 5 min | Free | -50% | Same | Quick fix |
| HF Download | 30 min | Free | Any | Slow start | Demo |
| Small Model | 3 hr | Free | 20 MB | Fast | Production |
| HF Inference | 1 hr | Free | 0 MB | Medium | Presentation |
| Split Backend | 2 hr | Paid | Any | Fast | Scale |

---

## Current Status

Your model: `model_foodseg(1).pth` (14.35 MB - actually OK!)

**Wait, your model is only 14.35 MB?**

That should fit on Render! What's the actual error you're getting?

Possible issues:
1. Total slug size (all dependencies) > 512 MB
2. transformers library too large
3. PyTorch too large

Check:
```bash
pip list | grep -E "torch|transformers"
```

If total size > 500 MB, use **Solution 2B (HF Download)** or **Solution 3 (Smaller model)**.
