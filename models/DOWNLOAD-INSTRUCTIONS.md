# Trained Model Download Instructions

**⚠️ IMPORTANT:** Model weights are NOT included in Git repository due to size (100MB+).

---

## Trained Model Files

### What You Need

| File | Size | Description |
|------|------|-------------|
| `food_classifier.pth` | ~100-200MB | PyTorch model weights |
| `class_names.json` | <1KB | Food category mappings |
| `model_config.json` | <1KB | Model architecture config |

---

## Download Options

### Option 1: GitHub Releases (Recommended)

**When model is trained:**

1. Go to: `https://github.com/YOUR_USERNAME/NutriO/releases`
2. Download latest release (e.g., v1.0.0)
3. Extract files:
   ```bash
   # Extract to models folder
   unzip food_classifier_v1.0.zip -d models/
   ```

### Option 2: Google Drive

**Link:** [To be added after model training]  
**Password:** None

**Download:**
```bash
# Using gdown (pip install gdown)
gdown YOUR_GOOGLE_DRIVE_FILE_ID -O models/food_classifier.pth
```

### Option 3: Hugging Face Hub

**Link:** [To be added]

```bash
# Using huggingface-hub
pip install huggingface-hub
python download_model.py
```

---

## Model Structure

After download, you should have:

```
models/
├── food_classifier.pth      # Main model weights
├── class_names.json         # Category mappings
├── model_config.json        # Architecture config
└── README.md                # This file
```

---

## Verify Model

```python
import torch
import json

# Load model
model = torch.load('models/food_classifier.pth')
model.eval()
print("✅ Model loaded successfully!")

# Check classes
with open('models/class_names.json') as f:
    classes = json.load(f)
print(f"📊 Number of classes: {len(classes)}")

# Check model size
import os
size_mb = os.path.getsize('models/food_classifier.pth') / (1024*1024)
print(f"💾 Model size: {size_mb:.2f} MB")
```

---

## For Team Members

### If Model Trained Locally

1. **Train model:**
   ```bash
   cd ml/training
   python train.py
   # Output: models/food_classifier.pth
   ```

2. **Model automatically saved** to `models/` folder

### If Downloading Pre-trained

1. **Clone repo** (model NOT included)
   ```bash
   git clone <repo-url>
   cd NutriO
   ```

2. **Download model** (choose option above)
   ```bash
   # Example: GitHub Release
   wget https://github.com/.../releases/download/v1.0.0/food_classifier.pth
   mv food_classifier.pth models/
   ```

3. **Verify**
   ```bash
   python -c "import torch; torch.load('models/food_classifier.pth'); print('✅ OK')"
   ```

4. **Run backend**
   ```bash
   cd backend
   python main.py
   ```

---

## Model Details

**When model is trained, fill this:**

- **Architecture:** ResNet50 / EfficientNet-B0 / [TBD]
- **Input Size:** 224x224 RGB
- **Number of Classes:** 20-30 / 101
- **Accuracy:** [TBD]% (top-1), [TBD]% (top-3)
- **Trained On:** Food-101 dataset
- **Framework:** PyTorch [version]
- **Training Date:** [TBD]
- **Trained By:** [Team Member Name]

---

## Model Performance

**To be filled after training:**

| Metric | Value |
|--------|-------|
| Top-1 Accuracy | TBD% |
| Top-3 Accuracy | TBD% |
| Inference Time | TBD ms |
| Model Size | TBD MB |
| Parameters | TBD M |

---

## Alternative: Train Your Own

Don't want to download? Train from scratch:

```bash
# 1. Download dataset first (see data/DOWNLOAD-INSTRUCTIONS.md)
# 2. Train model
cd ml/training
python train.py --epochs 20 --batch-size 32

# 3. Model saved automatically to models/
```

**Training time:**
- With GPU: ~2-4 hours
- With CPU: ~8-12 hours (not recommended)

---

## Troubleshooting

### "Model file not found"
```bash
# Check if file exists
ls models/food_classifier.pth

# If not, download from releases or train
```

### "RuntimeError: Attempting to deserialize..."
```bash
# Version mismatch - check PyTorch version
pip install torch==2.1.0 torchvision==0.16.0
```

### "CUDA out of memory"
```python
# Load to CPU instead
model = torch.load('models/food_classifier.pth', map_location='cpu')
```

---

**Last Updated:** 2026-12-14  
**Status:** Waiting for model training to complete
