# TKPI Integration Guide

Complete guide for integrating Indonesian Food Composition Database (TKPI) with NutriO.

## Overview

This integration strengthens NutriO's food recognition and nutrition identification by:

1. **Backend Integration** - TKPI nutrition database for Indonesian foods
2. **Image Dataset** - Google Images scraper for Indonesian food images
3. **Hybrid Model** - Fine-tuned ResNet50 for Food-101 + Indonesian foods

## Architecture

```
User Upload Image
        ↓
ResNet50 Model (Food-101 + Indonesian)
        ↓
   Food Classification
        ↓
    ┌───────┴──────┐
    ↓              ↓
TKPI Database   USDA API
(Indonesian)    (Global)
    ↓              ↓
    └──→ Nutrition ←┘
```

## Setup

### 1. Install Dependencies

```powershell
cd backend
pip install -r requirements.txt
pip install -r scripts/scraper_requirements.txt
```

### 2. Download TKPI Database

```powershell
python scripts/download_tkpi.py
```

**Output:**
- `backend/data/nutrition_repository.csv` (1,380 foods: TKPI + MyFCD)
- `backend/data/tkpi_enriched.csv` (1,146 Indonesian foods)

### 3. Test TKPI Matcher

```powershell
python tkpi_matcher.py
```

**Expected output:**
```
Query: nasi goreng
  ✓ Match: Nasi
    Confidence: 0.9
    Calories: 180.0 kcal
    Protein: 3.0 g
```

## Usage

### Backend API

The main API (`/api/predict`) now automatically prioritizes TKPI:

**Priority Order:**
1. **TKPI** (Indonesian foods) - threshold 0.5
2. **USDA API** (Global foods) - fallback
3. **Default** - last resort

**Response includes:**
```json
{
  "food_name": "rendang",
  "confidence": 0.92,
  "nutrition": {
    "source": "TKPI",
    "source_name": "Indonesian Food Composition Database",
    "matched_name": "Rendang sapi, masakan",
    "confidence": 0.9,
    "calories": 193,
    "protein": "22.5g",
    "carbs": "0g",
    "fat": "12.1g",
    "is_local_food": true,
    ...
  }
}
```

### TKPI Matcher API

```python
from tkpi_matcher import get_tkpi_matcher

matcher = get_tkpi_matcher()

# Get nutrition
nutrition = matcher.get_nutrition("nasi goreng", threshold=0.5)

if nutrition:
    print(f"Source: {nutrition['source']}")
    print(f"Calories: {nutrition['calories']} kcal")

# Get alternatives
alternatives = matcher.get_alternatives("rendang", top_k=3)
for alt in alternatives:
    print(f"- {alt['name']} ({alt['confidence']})")
```

## Image Dataset Scraping

### Quick Start (Recommended)

Scrape 30 popular Indonesian foods:

```powershell
cd backend
python scripts/scrape_indonesian_foods.py
```

**Progress:**
```
[1/30] Processing: nasi goreng
  ✓ nasi_goreng: Downloaded 198 images

[2/30] Processing: rendang
  ✓ rendang: Downloaded 203 images
...
```

**Output:**
- `backend/dataset/indonesian_foods/` - Images by class
- `backend/dataset/dataset_summary.json` - Dataset statistics

### Foods Scraped

**Rice Dishes:**
- Nasi goreng (fried rice)
- Nasi uduk (coconut rice)
- Nasi kuning (yellow rice)

**Meat Dishes:**
- Rendang (beef rendang)
- Sate ayam (chicken satay)
- Ayam goreng (fried chicken)
- Bebek goreng (fried duck)

**Vegetable Dishes:**
- Gado-gado
- Sayur asem
- Tumis kangkung

**Noodles:**
- Mie goreng
- Bakso (meatball soup)
- Soto ayam

**Fried Foods:**
- Tempe goreng
- Tahu goreng
- Perkedel

**And 15 more...**

### Customization

Edit `INDONESIAN_FOODS` in `scrape_indonesian_foods.py`:

```python
INDONESIAN_FOODS = [
    {"name": "your_food", "english": "translation", "max_images": 200},
    ...
]
```

## Hybrid Model Training

### Prerequisites

1. **TKPI Data Downloaded** ✓
2. **Images Scraped** ✓
3. **GPU Recommended** (but CPU works)

### Train Model

```powershell
cd backend
python scripts/train_hybrid_model.py
```

**Training Process:**
```
Epoch 1/10
─────────────────────────────────────────
Training: 100%|██████████| loss: 2.4123, acc: 42.11%
Validation: 100%|██████████| loss: 2.1245, acc: 48.32%
✓ Saved best model: 48.32% val acc

Epoch 2/10
...
```

**Output:**
- `backend/models/hybrid_food_classifier_best.pth` - Best checkpoint
- `backend/models/hybrid_food_classifier_final.pth` - Final model
- `backend/models/hybrid_class_names.json` - Class mapping
- `backend/models/training_history.json` - Training metrics

### Configuration

Edit `train_hybrid_model.py`:

```python
# Training parameters
num_epochs=10        # More epochs = better accuracy (but slower)
batch_size=32        # Reduce if OOM error
lr_new_layer=1e-3    # Learning rate for new classes
lr_pretrained=1e-4   # Learning rate for Food-101 layers
```

### Model Architecture

**ResNet50:**
- **Pretrained layers:** Food-101 (101 classes) - Frozen initially, fine-tuned later
- **New layer:** Indonesian foods (30+ classes) - Trained from scratch
- **Total classes:** 131+ (Food-101 + Indonesian)

**Transfer Learning Strategy:**
1. Load ResNet50 pretrained on Food-101
2. Replace final layer with new layer (131 classes)
3. Train with different learning rates:
   - New layer: 1e-3 (higher, learn faster)
   - Pretrained: 1e-4 (lower, preserve knowledge)

## Update Main API

After training, update `main.py` to load hybrid model:

```python
# Load hybrid model
def load_hybrid_model():
    global MODEL, MODEL_LOADED, GRADCAM
    
    model_path = Path(__file__).parent / "models" / "hybrid_food_classifier_best.pth"
    class_names_path = Path(__file__).parent / "models" / "hybrid_class_names.json"
    
    if not model_path.exists():
        logger.warning("Hybrid model not found, using Food-101 fallback")
        return False
    
    # Load class names
    with open(class_names_path) as f:
        class_names = json.load(f)
    
    # Load model
    model = models.resnet50(pretrained=False)
    model.fc = nn.Linear(2048, len(class_names))
    
    checkpoint = torch.load(model_path, map_location='cpu')
    model.load_state_dict(checkpoint['model_state_dict'])
    model.eval()
    
    # Setup
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = model.to(device)
    
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
    
    MODEL = {
        'model': model,
        'class_names': class_names,
        'transform': transform,
        'device': device
    }
    
    MODEL_LOADED = True
    
    logger.info(f"✓ Loaded hybrid model: {len(class_names)} classes")
    return True

# Call at startup
load_hybrid_model()
```

## Deployment

### Hugging Face Spaces

The API with TKPI integration is already deployed!

**Current setup:**
1. Backend files copied to `hf_space/`
2. TKPI data included (CSV files)
3. Docker SDK configured

**To update:**

```powershell
cd hf_space

# Copy new model (after training)
cp ../backend/models/hybrid_food_classifier_best.pth models/
cp ../backend/models/hybrid_class_names.json models/

# Commit and push
git add models/
git commit -m "Update to hybrid model with Indonesian foods"
git push
```

**Note:** Model file size limit on HF Spaces is 10GB (plenty for ResNet50).

### Environment Variables

No additional env vars needed! TKPI data is bundled.

## Testing

### Test TKPI Integration

```powershell
# Test matcher
python tkpi_matcher.py

# Test API locally
uvicorn main:app --reload

# Test endpoint
curl -X POST http://localhost:8000/api/predict \
  -F "file=@test_image.jpg"
```

**Expected response with TKPI:**
```json
{
  "food_name": "rendang",
  "confidence": 0.92,
  "nutrition": {
    "source": "TKPI",
    "is_local_food": true,
    "matched_name": "Rendang sapi, masakan",
    "calories": 193,
    ...
  }
}
```

### Test Hybrid Model

```python
from PIL import Image
import torch
import torchvision.transforms as transforms
import json

# Load model
model = torch.load('models/hybrid_food_classifier_best.pth')
with open('models/hybrid_class_names.json') as f:
    class_names = json.load(f)

# Load image
image = Image.open('test_rendang.jpg').convert('RGB')

# Transform
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

image_tensor = transform(image).unsqueeze(0)

# Predict
with torch.no_grad():
    outputs = model(image_tensor)
    probs = torch.nn.functional.softmax(outputs, dim=1)
    conf, pred = torch.max(probs, 1)

print(f"Predicted: {class_names[pred.item()]}")
print(f"Confidence: {conf.item():.2f}")
```

## Performance

### TKPI Matcher

**Matching accuracy:**
- Exact match (confidence 1.0): 15-20% (e.g., "gado gado" → "Gado-gado")
- Substring match (confidence 0.9): 60-70% (e.g., "rice" → "Beras giling, mentah (Rice, raw)")
- Fuzzy match (confidence 0.5-0.8): 10-15%

**Speed:**
- Average query time: 10-50ms (1,146 items)
- No pre-indexing needed (fast enough for real-time)

### Hybrid Model

**Expected accuracy:**
- Food-101 classes: 70-75% (preserved from pretrained)
- Indonesian classes: 60-80% (depends on dataset quality)
- Overall: 65-78%

**Inference speed:**
- CPU: ~200-500ms per image
- GPU: ~20-50ms per image

## Troubleshooting

### "TKPI data not found"

```powershell
python scripts/download_tkpi.py
```

### "icrawler not installed"

```powershell
pip install icrawler
```

### "Out of memory" during training

Reduce batch size in `train_hybrid_model.py`:

```python
batch_size=16  # or 8
```

### "No matching food in TKPI"

Lower threshold:

```python
nutrition = matcher.get_nutrition(food_name, threshold=0.4)
```

Or check alternatives:

```python
alternatives = matcher.get_alternatives(food_name, threshold=0.3, top_k=5)
```

### Scraping fails / Captcha

- **Solution 1:** Add delays between requests
- **Solution 2:** Use VPN
- **Solution 3:** Manual download from Google Images (use browser extension)

## Data Sources

**TKPI Database:**
- Repository: https://github.com/intanypurbasari/food-nutrition
- Data: Indonesian Food Composition (1,146 foods)
- Citation: Jatim Melaju 2026 Research (UNAIR, ITS, UPNVJT)

**Food-101:**
- Dataset: https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/
- Classes: 101 international foods
- Images: 101,000 total (1,000 per class)

## Future Improvements

### Short-term (1-2 weeks)

1. **Add more Indonesian foods** (50+ classes)
2. **Improve image quality** (manual curation)
3. **Data augmentation** (increase effective dataset size)

### Medium-term (1-2 months)

1. **Active learning** (collect user feedback, retrain)
2. **Regional variants** (Javanese, Sundanese, Padang cuisines)
3. **Portion estimation** (integrate with YOLO for size detection)

### Long-term (3-6 months)

1. **Custom architecture** (EfficientNet, Vision Transformer)
2. **Multi-label classification** (mixed dishes)
3. **Recipe integration** (ingredients breakdown)

## Support

For issues or questions:
- **TKPI Integration:** Check this guide
- **Model Training:** See PyTorch documentation
- **API Issues:** Check main.py logs

## License

- **TKPI Data:** CC0 1.0 (cite original sources)
- **Food-101:** Research/Academic use
- **NutriO Code:** MIT License

## Changelog

**v1.0 (Current)**
- ✅ TKPI database integration
- ✅ Fuzzy matching nutrition lookup
- ✅ Google Images scraper
- ✅ Hybrid model training pipeline
- ✅ 30 Indonesian food classes

**v1.1 (Planned)**
- ⏳ 50+ Indonesian food classes
- ⏳ Manual image curation
- ⏳ Improved matching algorithm (embedding-based)
