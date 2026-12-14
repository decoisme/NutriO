---
title: NutriO API
emoji: 🥗
colorFrom: green
colorTo: blue
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
license: mit
---

# NutriO API - Food Recognition & Nutrition Analysis

AI-Powered food recognition using ResNet50 trained on Food-101 dataset with USDA nutrition database integration.

## Features

- 🔍 **Single Food Detection** - Identify one food item with confidence scores
- 📦 **Multi-Food Detection** - Automatically detect multiple foods in one image
- 🧠 **Visual Explainability** - Grad-CAM heatmaps showing model attention
- 🥗 **Nutrition Analysis** - Fetch nutrition data from USDA API
- ⚡ **Fast Inference** - Optimized for CPU deployment

## API Endpoints

### 1. Predict Food (Smart Auto-Detection)
```bash
POST /api/predict
Content-Type: multipart/form-data

# Returns single or multi-food result automatically
```

### 2. Predict with Explanation
```bash
POST /api/predict/explain

# Returns prediction + Grad-CAM heatmap
```

### 3. Multi-Food Detection (Explicit)
```bash
POST /api/predict/multi

# Always returns multi-food detection
```

### 4. Health Check
```bash
GET /health

# Returns: {"status":"healthy","model_loaded":true}
```

## Usage Example

### Python
```python
import requests

url = "https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api/api/predict"
files = {"file": open("food.jpg", "rb")}
response = requests.post(url, files=files)

print(response.json())
# {
#   "food_name": "Pizza",
#   "confidence": 0.92,
#   "nutrition": {
#     "calories": 266,
#     "protein": "11.0g",
#     "carbs": "33.0g",
#     "fat": "10.0g"
#   }
# }
```

### cURL
```bash
curl -X POST \
  -F "file=@pizza.jpg" \
  https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api/api/predict
```

### JavaScript
```javascript
const formData = new FormData();
formData.append('file', imageFile);

fetch('https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api/api/predict', {
  method: 'POST',
  body: formData
})
.then(res => res.json())
.then(data => console.log(data));
```

## Model Details

- **Architecture:** ResNet50
- **Dataset:** Food-101 (101 food categories)
- **Training:** 10 epochs
- **Accuracy:** ~74%
- **Model Size:** 91 MB
- **Classes:** 101 (apple_pie, baby_back_ribs, baklava, etc.)

## Tech Stack

- **Framework:** FastAPI + Gradio
- **ML:** PyTorch, torchvision
- **CV:** OpenCV (multi-detection)
- **Data:** USDA FoodData Central API

## GitHub Repository

[decoisme/NutriO](https://github.com/decoisme/NutriO)

## License

MIT License - See [LICENSE](LICENSE) file
