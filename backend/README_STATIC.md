---
title: NutriO API
emoji: 🥗
colorFrom: green
colorTo: blue
sdk: static
app_file: index.html
pinned: false
license: mit
---

# NutriO API - Food Recognition & Nutrition Analysis

AI-Powered food recognition using ResNet50 trained on Food-101 dataset.

## API Endpoints

Base URL: `https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api`

### 1. Health Check
```bash
GET /health
```

### 2. Predict Food
```bash
POST /api/predict
Content-Type: multipart/form-data

# Upload image file
```

### 3. Predict with Explanation (Grad-CAM)
```bash
POST /api/predict/explain
```

### 4. Multi-Food Detection
```bash
POST /api/predict/multi
```

## Usage

```python
import requests

url = "https://YOUR_USERNAME-nutrio-api.hf.space/api/predict"
files = {"file": open("food.jpg", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

## Model

- Architecture: ResNet50
- Dataset: Food-101 (101 classes)
- Accuracy: ~74%

## GitHub

[decoisme/NutriO](https://github.com/decoisme/NutriO)
