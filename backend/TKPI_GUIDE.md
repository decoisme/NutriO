# TKPI Integration Guide

## Overview

NutriO integrates the **Indonesian Food Composition Database (TKPI)** to provide accurate nutrition information for Indonesian foods.

**Data Source:** https://github.com/intanypurbasari/food-nutrition  
**Research:** Jatim Melaju 2026 (UNAIR, ITS, UPNVJT)

---

## Setup (5 minutes)

```powershell
cd backend

# Install dependencies
pip install -r requirements.txt

# Download TKPI database
python scripts/download_tkpi.py

# Test matcher
python tkpi_matcher.py
```

**Output:**
- `backend/data/nutrition_repository.csv` - 1,380 foods (TKPI + MyFCD)
- `backend/data/tkpi_enriched.csv` - 1,146 Indonesian foods

---

## How It Works

### 1. Nutrition Lookup Priority

```
Food Name Input
      ↓
  TKPI Database (Indonesian foods)
      ↓ (if not found)
  USDA API (Global foods)
      ↓ (if fails)
  Default Values
```

### 2. Fuzzy Matching

The TKPI matcher uses fuzzy string matching to find foods:

```python
from tkpi_matcher import get_tkpi_matcher

matcher = get_tkpi_matcher()

# Get nutrition
nutrition = matcher.get_nutrition("nasi goreng", threshold=0.5)

if nutrition:
    print(f"Source: {nutrition['source']}")  # "TKPI"
    print(f"Matched: {nutrition['matched_name']}")  # "Nasi"
    print(f"Calories: {nutrition['calories']} kcal")  # 180
```

### 3. API Integration

The main API automatically uses TKPI:

**Request:**
```bash
POST /api/predict
Content-Type: multipart/form-data
file: food_image.jpg
```

**Response:**
```json
{
  "food_name": "Rendang",
  "confidence": 0.92,
  "nutrition": {
    "source": "TKPI",
    "source_name": "Indonesian Food Composition Database",
    "matched_name": "Rendang sapi, masakan",
    "confidence": 0.9,
    "is_local_food": true,
    "calories": 193,
    "protein": "22.5g",
    "carbohydrates": "0g",
    "fat": "12.1g",
    "fiber": "0g",
    "calcium": "15mg",
    "iron": "2.8mg",
    "vitamin_a": "0mcg",
    "vitamin_c": "0mg",
    "serving_size": "100g"
  }
}
```

---

## TKPI Database

**Contents:**
- **1,146 Indonesian foods** from TKPI
- **234 Malaysian foods** from MyFCD
- **30+ nutrients** per food (macros, vitamins, minerals)

**Nutrient Coverage:**
- Macronutrients: calories, protein, carbs, fat, fiber
- Minerals: calcium, iron, zinc, phosphorus, sodium, potassium, magnesium
- Vitamins: A, C, B1, B2, B6, B12, niacin
- Additional: water, ash, sugars, saturated fat, cholesterol

---

## Examples

### Example 1: Indonesian Foods

```python
matcher = get_tkpi_matcher()

# Nasi goreng
nutrition = matcher.get_nutrition("nasi goreng")
# Match: "Nasi" (confidence: 0.9)
# Calories: 180 kcal

# Rendang
nutrition = matcher.get_nutrition("rendang")
# Match: "Rendang sapi, masakan" (confidence: 0.9)
# Calories: 193 kcal

# Gado-gado
nutrition = matcher.get_nutrition("gado gado")
# Match: "Gado-gado" (confidence: 1.0)
# Calories: 137 kcal
```

### Example 2: English Names

```python
# Rice
nutrition = matcher.get_nutrition("rice")
# Match: "Beras giling, mentah (Rice, raw)" (confidence: 0.9)

# Chicken
nutrition = matcher.get_nutrition("chicken")
# Match: "Ayam, daging, segar (Chicken, meat, fresh)" (confidence: 0.9)
```

### Example 3: Get Alternatives

```python
# Get top 3 matches
alternatives = matcher.get_alternatives("sate", threshold=0.4, top_k=3)

for alt in alternatives:
    print(f"- {alt['name']} (confidence: {alt['confidence']})")

# Output:
# - Sate, penyu, masakan (0.9)
# - Sate pusut, masakan (0.9)
# - Sate Bandeng (0.9)
```

---

## Configuration

### Matching Threshold

Adjust confidence threshold (default: 0.5):

```python
# Stricter matching (fewer results, higher confidence)
nutrition = matcher.get_nutrition("food", threshold=0.7)

# Looser matching (more results, lower confidence)
nutrition = matcher.get_nutrition("food", threshold=0.3)
```

### API Response Format

The API automatically includes source information:

```json
{
  "source": "TKPI",  // or "USDA" or "default"
  "source_name": "Indonesian Food Composition Database",
  "is_local_food": true,  // true if from TKPI
  "matched_name": "Food name in database",
  "confidence": 0.9,  // matching confidence (0-1)
  ...nutrition data...
}
```

---

## Testing

### Test TKPI Matcher

```powershell
cd backend
python tkpi_matcher.py
```

**Expected output:**
```
Query: nasi goreng
  ✓ Match: Nasi (confidence: 0.9)
    Calories: 180.0 kcal
    Protein: 3.0 g

Query: rendang
  ✓ Match: Rendang sapi, masakan (confidence: 0.9)
    Calories: 193.0 kcal
    Protein: 22.5 g
```

### Test API

```powershell
# Start server
uvicorn main:app --reload

# Test health
curl http://localhost:8000/health

# Test prediction
curl -X POST http://localhost:8000/api/predict -F "file=@food.jpg"
```

---

## Performance

| Metric | Value |
|--------|-------|
| Database size | 1,380 foods |
| Query time | 10-50ms |
| Memory usage | ~5MB |
| Exact match rate | 15-20% |
| Substring match | 60-70% |
| Fuzzy match | 10-15% |

---

## Troubleshooting

### "TKPI data not found"

```powershell
python scripts/download_tkpi.py
```

### "No matching food"

Try lowering threshold or check alternatives:

```python
nutrition = matcher.get_nutrition(food, threshold=0.3)
alternatives = matcher.get_alternatives(food, threshold=0.2, top_k=5)
```

### "API returns USDA instead of TKPI"

This is expected for non-Indonesian foods. Check the `source` field in response:
- `source: "TKPI"` = Indonesian food found
- `source: "USDA"` = Global food (fallback)
- `source: "default"` = No data found

---

## Data Citation

When using TKPI data, cite:

**Repository:**
- https://github.com/intanypurbasari/food-nutrition

**Research:**
- Jatim Melaju 2026 Research (UNAIR, ITS, UPNVJT)
- Cross-Database Transfer Imputation for Southeast Asian Food Composition

**License:**
- Code: MIT
- Data: CC0 1.0 (cite original sources)

---

## Next Steps

1. **Add your trained model** to `backend/models/`
2. **Update model loading** in `main.py`
3. **Test with Indonesian food images**
4. **Deploy to Hugging Face Spaces**

For model integration, see: `README.md`
