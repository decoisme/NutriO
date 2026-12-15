# Setup Deployment dengan Hugging Face Model Storage

## Step 1: Upload Model ke Hugging Face

### 1.1 Install Hugging Face CLI
```bash
pip install huggingface_hub
```

### 1.2 Login
```bash
huggingface-cli login
```
Paste your token dari: https://huggingface.co/settings/tokens

### 1.3 Upload Model
```bash
cd backend/models
huggingface-cli upload YOUR_USERNAME/nutrio-food-model model_foodseg(1).pth
huggingface-cli upload YOUR_USERNAME/nutrio-food-model nutrition_db.json
```

Replace `YOUR_USERNAME` dengan username Hugging Face kamu.

---

## Step 2: Update Backend Code

### 2.1 Add download function in main.py

```python
import os
from huggingface_hub import hf_hub_download

MODEL_REPO = os.getenv("HF_MODEL_REPO", "YOUR_USERNAME/nutrio-food-model")

@app.on_event("startup")
async def load_model():
    global MODEL, MODEL_LOADED, NUTRITION_DB, PROCESSOR
    
    try:
        models_dir = Path(__file__).parent / "models"
        models_dir.mkdir(exist_ok=True)
        
        # Download from Hugging Face if not exists
        model_path = models_dir / "model_foodseg(1).pth"
        nutrition_path = models_dir / "nutrition_db.json"
        
        if not model_path.exists():
            logger.info("Downloading model from Hugging Face...")
            model_path = hf_hub_download(
                repo_id=MODEL_REPO,
                filename="model_foodseg(1).pth",
                local_dir=models_dir,
                local_dir_use_symlinks=False
            )
        
        if not nutrition_path.exists():
            logger.info("Downloading nutrition DB from Hugging Face...")
            nutrition_path = hf_hub_download(
                repo_id=MODEL_REPO,
                filename="nutrition_db.json",
                local_dir=models_dir,
                local_dir_use_symlinks=False
            )
        
        # Load nutrition database
        with open(nutrition_path, 'r', encoding='utf-8') as f:
            NUTRITION_DB = json.load(f)
        
        # ... rest of model loading code ...
```

### 2.2 Add to requirements.txt
```
huggingface_hub>=0.19.0
```

### 2.3 Create .gitignore for models
```bash
echo "backend/models/*.pth" >> .gitignore
echo "backend/models/*.pt" >> .gitignore
```

---

## Step 3: Deploy to Render

### 3.1 Create render.yaml
```yaml
services:
  - type: web
    name: nutrio-backend
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "uvicorn main:app --host 0.0.0.0 --port $PORT"
    envVars:
      - key: HF_MODEL_REPO
        value: YOUR_USERNAME/nutrio-food-model
      - key: PYTHON_VERSION
        value: 3.11.0
```

### 3.2 Push to GitHub
```bash
git add .
git commit -m "Setup HF model download"
git push
```

### 3.3 Connect to Render
1. Go to render.com
2. New → Web Service
3. Connect GitHub repo
4. It will auto-detect render.yaml

---

## Step 4: Set Environment Variables

In Render dashboard:
- `HF_MODEL_REPO` = `YOUR_USERNAME/nutrio-food-model`

---

## Benefits

✅ Model not in Git (smaller repo)
✅ Model not in deployment slug (faster builds)
✅ Can update model without redeploying
✅ Works on Render free tier

## Drawbacks

⚠️ First startup slow (~2-3 min to download model)
⚠️ Requires internet connection

---

## Alternative: Use CPU-only PyTorch

If you still hit size limits, use CPU-only torch:

### requirements.txt
```txt
--extra-index-url https://download.pytorch.org/whl/cpu
torch==2.1.0+cpu
torchvision==0.16.0+cpu
```

This reduces torch from 800MB → 200MB!

---

## Quick Start Command

```bash
# 1. Install HF CLI
pip install huggingface_hub

# 2. Login
huggingface-cli login

# 3. Upload
cd backend/models
huggingface-cli upload YOUR_USERNAME/nutrio-food-model .

# 4. Update main.py (see above)

# 5. Deploy!
```
