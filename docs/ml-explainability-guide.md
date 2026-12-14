# ML Explainability & Multi-Food Detection Guide

## Overview

NutriO sekarang mendukung 2 fitur advanced untuk deep learning analysis:

### 1. **Visual Explainability (Grad-CAM)**
Menampilkan heatmap yang menunjukkan area mana dalam gambar yang paling mempengaruhi keputusan model.

### 2. **Multi-Food Detection**
Mendeteksi dan mengklasifikasi beberapa jenis makanan dalam satu foto secara bersamaan.

---

## 1. Visual Explainability (Grad-CAM)

### Apa itu Grad-CAM?

**Gradient-weighted Class Activation Mapping (Grad-CAM)** adalah teknik visualisasi yang menunjukkan:
- 🔴 Area merah = bagian gambar yang paling penting untuk prediksi
- 🟡 Area kuning = bagian dengan pengaruh sedang
- 🔵 Area biru = bagian dengan pengaruh rendah

### How It Works

```
Input Image → ResNet50 → Prediction
                ↓
           Layer 4 Activations
                ↓
        Gradient Backprop
                ↓
      Weighted Activation Map
                ↓
           Heatmap Overlay
```

**Technical Details:**
1. Forward pass menghasilkan prediksi
2. Backward pass menghitung gradients dari predicted class
3. Gradients di-average untuk mendapatkan importance weights
4. Weights dikali dengan activation maps
5. Hasil di-normalize dan di-overlay pada gambar asli

### API Endpoint

**POST** `/api/predict/explain`

**Request:**
```bash
curl -X POST "http://localhost:8000/api/predict/explain" \
  -F "file=@pizza.jpg"
```

**Response:**
```json
{
  "food_name": "Pizza",
  "confidence": 0.92,
  "nutrition": {
    "calories": 266,
    "protein": "11.0g",
    "carbs": "33.0g",
    "fat": "10.0g"
  },
  "explanation": {
    "heatmap_image": "data:image/png;base64,...",
    "focus_intensity": 0.87,
    "focus_spread": 0.23,
    "explanation": "Model sangat yakin dengan prediksi ini. Analisis visual menunjukkan fokus pada area spesifik yang jelas..."
  }
}
```

**Fields:**
- `heatmap_image`: Base64-encoded image dengan heatmap overlay
- `focus_intensity`: Intensitas fokus maksimum (0-1)
- `focus_spread`: Persentase area high-attention (0-1)
- `explanation`: Penjelasan text dalam Bahasa Indonesia

### Interpretasi Hasil

#### High Confidence + Focused Attention
```
confidence: 0.92
focus_intensity: 0.87
focus_spread: 0.23
```
✅ **Model sangat yakin** - Fokus pada area spesifik (mis: topping pizza)

#### Medium Confidence + Scattered Attention
```
confidence: 0.68
focus_intensity: 0.54
focus_spread: 0.61
```
⚠️ **Model kurang yakin** - Perhatian tersebar, mungkin ada ambiguitas

#### Low Confidence
```
confidence: 0.42
focus_intensity: 0.31
focus_spread: 0.78
```
❌ **Model tidak yakin** - Gambar mungkin bukan makanan atau di luar training data

---

## 2. Multi-Food Detection

### Overview

Mendeteksi **hingga 5 jenis makanan** dalam satu foto secara bersamaan dengan:
- 📦 Bounding boxes untuk setiap makanan
- 🏷️ Label dan confidence score
- 🍽️ Nutrition summary gabungan

### How It Works

```
Input Image
    ↓
Region Proposals (Selective Search / Grid)
    ↓
Classify Each Region (ResNet50)
    ↓
Filter by Confidence (>0.6)
    ↓
Non-Maximum Suppression (NMS)
    ↓
Top 5 Detections
```

**Technical Details:**

1. **Region Proposals:**
   - Primary: Selective Search (OpenCV contrib)
   - Fallback: Grid-based sliding windows

2. **Classification:**
   - Setiap region di-crop dan di-resize ke 224x224
   - Diklasifikasi menggunakan ResNet50
   - Filter dengan `confidence_threshold=0.6`

3. **NMS (Non-Maximum Suppression):**
   - Remove overlapping detections (IoU > 0.3)
   - Keep different foods even if overlapping

4. **Nutrition Aggregation:**
   - Sum calories, protein, carbs, fat, fiber
   - Provide combined nutrition summary

### API Endpoint

**POST** `/api/predict/multi`

**Request:**
```bash
curl -X POST "http://localhost:8000/api/predict/multi" \
  -F "file=@breakfast_plate.jpg"
```

**Response:**
```json
{
  "detections": [
    {
      "food_name": "Scrambled Eggs",
      "confidence": 0.89,
      "bounding_box": [120, 80, 200, 150],
      "nutrition": {
        "calories": 155,
        "protein": "13.0g",
        "carbs": "1.1g",
        "fat": "11.0g"
      }
    },
    {
      "food_name": "Toast",
      "confidence": 0.92,
      "bounding_box": [340, 100, 180, 160],
      "nutrition": {
        "calories": 79,
        "protein": "2.7g",
        "carbs": "14.6g",
        "fat": "1.0g"
      }
    },
    {
      "food_name": "Orange",
      "confidence": 0.87,
      "bounding_box": [550, 120, 140, 140],
      "nutrition": {
        "calories": 47,
        "protein": "0.9g",
        "carbs": "11.8g",
        "fat": "0.1g"
      }
    }
  ],
  "total_items": 3,
  "combined_nutrition": {
    "calories": 281,
    "protein": "16.6g",
    "carbs": "27.5g",
    "fat": "12.1g",
    "fiber": "2.4g",
    "serving_size": "Combined"
  },
  "annotated_image": "data:image/png;base64,..."
}
```

**Fields:**
- `detections`: Array of detected foods
- `bounding_box`: [x, y, width, height] in pixels
- `combined_nutrition`: Total nutrition dari semua makanan
- `annotated_image`: Gambar dengan bounding boxes dan labels

### Limitations

1. **Performance:**
   - Proses lebih lambat (~5-10 detik)
   - Gunakan untuk batch analysis, bukan real-time

2. **Accuracy:**
   - Optimal untuk makanan yang terpisah jelas
   - Kesulitan dengan makanan yang overlap/tercampur
   - Best with 2-5 items, beyond that may miss some

3. **Region Proposals:**
   - Selective Search memerlukan `opencv-contrib-python`
   - Fallback ke grid-based jika tidak tersedia
   - Grid-based lebih lambat tapi lebih reliable

---

## Integration Examples

### Frontend Example (React)

#### 1. Visual Explainability

```typescript
// ExplainableUpload.tsx
const analyzeWithExplanation = async (file: File) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post(
    `${API_BASE_URL}/api/predict/explain`,
    formData
  );
  
  setHeatmapUrl(response.data.explanation.heatmap_image);
  setExplanationText(response.data.explanation.explanation);
};
```

**UI Display:**
```tsx
<div className="explanation-view">
  <img src={heatmapUrl} alt="Heatmap" />
  <p>{explanationText}</p>
  <div className="metrics">
    <span>Confidence: {(confidence * 100).toFixed(0)}%</span>
    <span>Focus: {(focusIntensity * 100).toFixed(0)}%</span>
  </div>
</div>
```

#### 2. Multi-Food Detection

```typescript
// MultiDetection.tsx
const detectMultipleFoods = async (file: File) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post(
    `${API_BASE_URL}/api/predict/multi`,
    formData
  );
  
  setDetections(response.data.detections);
  setCombinedNutrition(response.data.combined_nutrition);
  setAnnotatedImage(response.data.annotated_image);
};
```

**UI Display:**
```tsx
<div className="multi-detection-view">
  <img src={annotatedImage} alt="Detections" />
  
  <h3>Detected Foods ({totalItems})</h3>
  {detections.map((det, idx) => (
    <div key={idx} className="detection-item">
      <h4>{det.food_name}</h4>
      <span>{(det.confidence * 100).toFixed(0)}%</span>
      <NutritionCard nutrition={det.nutrition} />
    </div>
  ))}
  
  <div className="combined-summary">
    <h3>Total Nutrition</h3>
    <NutritionCard nutrition={combinedNutrition} />
  </div>
</div>
```

---

## Testing

### 1. Test Visual Explainability

```bash
# Local
curl -X POST "http://localhost:8000/api/predict/explain" \
  -F "file=@test_images/pizza.jpg" \
  | jq '.explanation.heatmap_image' \
  | sed 's/"//g' > heatmap_base64.txt

# Decode and view
base64 -d heatmap_base64.txt > heatmap.png
open heatmap.png
```

### 2. Test Multi-Detection

```bash
# Local
curl -X POST "http://localhost:8000/api/predict/multi" \
  -F "file=@test_images/breakfast.jpg" \
  | jq '.'

# Check results
# - Should detect 2-5 items
# - Each with bounding_box
# - Combined nutrition should sum correctly
```

---

## Performance Optimization

### 1. Grad-CAM
- **CPU:** ~1-2 seconds per image
- **GPU:** ~0.3-0.5 seconds per image

### 2. Multi-Detection
- **Selective Search:** ~5-7 seconds
- **Grid-based:** ~8-12 seconds
- **With GPU:** 2-3x faster

### Tips:
1. Use GPU if available: `device = torch.device("cuda")`
2. Batch process multiple images
3. Cache results for repeat queries
4. Use lower confidence threshold for more detections
5. Limit `max_detections` to 3-5 for speed

---

## Troubleshooting

### Grad-CAM Issues

**Problem:** Heatmap shows no focus
```python
# Solution: Check if model is in eval mode
model.eval()
```

**Problem:** All areas highlighted
```python
# Solution: Increase threshold or check normalization
cam = (cam - cam.min()) / (cam.max() - cam.min() + 1e-8)
```

### Multi-Detection Issues

**Problem:** No detections found
```python
# Solution 1: Lower confidence threshold
MULTI_DETECTOR.confidence_threshold = 0.5

# Solution 2: Use grid-based proposals
# Already fallback if Selective Search fails
```

**Problem:** Too many overlapping boxes
```python
# Solution: Increase NMS threshold
detections = self._non_max_suppression(detections, iou_threshold=0.5)
```

---

## Future Improvements

1. **Object Detection Model:**
   - Replace Selective Search with YOLO/Faster R-CNN
   - Faster and more accurate
   - End-to-end trainable

2. **Semantic Segmentation:**
   - Pixel-level food segmentation
   - Better for mixed/overlapping foods

3. **Attention Mechanisms:**
   - Replace Grad-CAM with attention maps
   - More interpretable

4. **Real-time Processing:**
   - Optimize for mobile inference
   - TensorFlow Lite / ONNX export

---

## References

- **Grad-CAM Paper:** [Grad-CAM: Visual Explanations from Deep Networks](https://arxiv.org/abs/1610.02391)
- **Selective Search:** [Selective Search for Object Recognition](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf)
- **NMS Algorithm:** [Non-Maximum Suppression](https://learnopencv.com/non-maximum-suppression-theory-and-implementation-in-pytorch/)

---

## Summary

✅ **Grad-CAM** - Visualisasi area fokus model (1-2 detik)
✅ **Multi-Detection** - Deteksi 2-5 makanan sekaligus (5-10 detik)
✅ **Combined Nutrition** - Total kalori dan nutrisi
✅ **Annotated Images** - Bounding boxes + labels

**Use Cases:**
- 📊 Research & Analysis - Understand model behavior
- 🍽️ Meal Planning - Scan entire plate
- 📱 Diet Tracking - Quick multi-food logging
