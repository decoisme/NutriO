# USDA FoodData Central API - Complete Guide

## 🎯 What is USDA FoodData Central?

USDA (United States Department of Agriculture) menyediakan database nutrisi terbesar di dunia dengan **850,000+ makanan** secara **GRATIS!**

**Website:** https://fdc.nal.usda.gov/  
**API Docs:** https://fdc.nal.usda.gov/api-guide.html

---

## 🔑 Step 1: Get API Key (Optional tapi Recommended)

### Without API Key:
- ✅ Works immediately
- ⚠️ Limited to **1,000 requests/hour**
- ⚠️ Shared rate limit dengan semua user

### With API Key (FREE):
- ✅ **10,000 requests/hour** (jauh lebih banyak!)
- ✅ Dedicated rate limit
- ✅ Better for production

### How to Get:
1. Go to: https://fdc.nal.usda.gov/api-key-signup.html
2. Fill form:
   - Name: Your name
   - Email: Your email
   - Organization: BINUS University
   - Intended Use: Academic project - nutrition tracking app
3. Submit
4. ✅ Check email for API key!

**Example API Key:**
```
abc123def456ghi789jkl012mno345pqr678
```

---

## 📡 Step 2: Test API

### Method 1: Browser (Easiest!)

Tanpa API key:
```
https://api.nal.usda.gov/fdc/v1/foods/search?query=pizza
```

Dengan API key:
```
https://api.nal.usda.gov/fdc/v1/foods/search?query=pizza&api_key=YOUR_KEY
```

Copy URL ke browser → Enter → Lihat JSON!

### Method 2: Python Script

Sudah ada file `test_usda_api.py`! Run:

```powershell
cd backend
python test_usda_api.py
```

Output:
- ✅ Search results for common foods
- ✅ Detailed nutrition info
- ✅ Creates `food_mapping.json` automatically!

---

## 🔧 Step 3: Integration ke Backend

### Create Nutrition Service

```python
# backend/services/nutrition_service.py

import requests
import json
from typing import Dict, Optional

class NutritionService:
    def __init__(self, api_key: str = "DEMO_KEY"):
        self.api_key = api_key
        self.base_url = "https://api.nal.usda.gov/fdc/v1"
        self.cache = self._load_cache()
    
    def _load_cache(self) -> Dict:
        """Load pre-mapped foods from JSON"""
        try:
            with open("food_mapping.json", "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def get_nutrition(self, food_name: str) -> Dict:
        """
        Get nutrition data for a food item
        
        Args:
            food_name: Name of food (e.g., "pizza", "burger")
        
        Returns:
            Dict with calories, protein, carbs, fat per 100g
        """
        food_name = food_name.lower()
        
        # Check cache first
        if food_name in self.cache:
            print(f"✅ Using cached data for: {food_name}")
            return self.cache[food_name]["nutrition_per_100g"]
        
        # Search USDA API
        print(f"🔍 Searching USDA for: {food_name}")
        nutrition = self._search_usda(food_name)
        
        if nutrition:
            # Cache for future use
            self.cache[food_name] = {
                "name": food_name,
                "nutrition_per_100g": nutrition
            }
            self._save_cache()
            return nutrition
        
        # Fallback to default
        return {
            "calories": 0,
            "protein": 0,
            "carbs": 0,
            "fat": 0
        }
    
    def _search_usda(self, query: str) -> Optional[Dict]:
        """Search USDA API"""
        url = f"{self.base_url}/foods/search"
        params = {
            "query": query,
            "api_key": self.api_key,
            "pageSize": 1,
            "dataType": ["Foundation", "SR Legacy"]
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            foods = data.get("foods", [])
            
            if not foods:
                return None
            
            # Get first result
            food = foods[0]
            nutrients = food.get("foodNutrients", [])
            
            return self._extract_nutrition(nutrients)
            
        except Exception as e:
            print(f"❌ USDA API error: {e}")
            return None
    
    def _extract_nutrition(self, nutrients) -> Dict:
        """Extract main macros from nutrients list"""
        nutrition = {
            "calories": 0,
            "protein": 0,
            "carbs": 0,
            "fat": 0
        }
        
        for nutrient in nutrients:
            name = nutrient.get("nutrientName", "")
            value = nutrient.get("value", 0)
            
            if "Energy" in name:
                nutrition["calories"] = round(value, 1)
            elif "Protein" in name:
                nutrition["protein"] = round(value, 1)
            elif "Carbohydrate" in name:
                nutrition["carbs"] = round(value, 1)
            elif "Total lipid" in name or "Fat" in name:
                nutrition["fat"] = round(value, 1)
        
        return nutrition
    
    def _save_cache(self):
        """Save cache to JSON"""
        with open("food_mapping.json", "w") as f:
            json.dump(self.cache, f, indent=2)

# Example usage
if __name__ == "__main__":
    service = NutritionService()
    
    # Get nutrition for pizza
    pizza_nutrition = service.get_nutrition("pizza")
    print(pizza_nutrition)
    # Output: {'calories': 266, 'protein': 11.0, 'carbs': 33.0, 'fat': 10.0}
```

### Use in FastAPI Backend

```python
# backend/main.py

from fastapi import FastAPI, File, UploadFile
from services.nutrition_service import NutritionService
from services.ml_service import predict_food_class

app = FastAPI()
nutrition_service = NutritionService(api_key="YOUR_API_KEY")

@app.post("/api/predict")
async def predict(image: UploadFile = File(...)):
    # 1. ML Model predicts food
    food_name, confidence = predict_food_class(image)
    
    # 2. Get nutrition from USDA
    nutrition = nutrition_service.get_nutrition(food_name)
    
    return {
        "success": True,
        "prediction": {
            "food_name": food_name,
            "confidence": confidence
        },
        "nutrition_per_100g": nutrition
    }
```

---

## 📊 API Endpoints

### 1. Search Foods

**Endpoint:** `GET /foods/search`

**Parameters:**
- `query` (required): Food name to search
- `api_key` (optional): Your API key
- `pageSize` (optional): Number of results (default: 50, max: 200)
- `dataType` (optional): Filter by data type

**Example:**
```
GET https://api.nal.usda.gov/fdc/v1/foods/search?query=pizza&pageSize=5
```

**Response:**
```json
{
  "foods": [
    {
      "fdcId": 172041,
      "description": "PIZZA HUT 12\" Cheese Pizza, Pan Crust",
      "foodNutrients": [
        {"nutrientName": "Energy", "value": 280},
        {"nutrientName": "Protein", "value": 11.73},
        ...
      ]
    }
  ],
  "totalHits": 5000,
  "currentPage": 1
}
```

### 2. Get Food by ID

**Endpoint:** `GET /food/{fdcId}`

**Example:**
```
GET https://api.nal.usda.gov/fdc/v1/food/172041?api_key=DEMO_KEY
```

**Response:** Detailed nutrition info for specific food.

---

## 🗺️ Food Mapping Strategy

### Option 1: Pre-mapped (Recommended for 20-30 foods)

Create `food_mapping.json` dengan 20-30 makanan yang akan dideteksi model:

```json
{
  "pizza": {
    "usda_id": "172041",
    "name": "Pizza, cheese, regular crust",
    "nutrition_per_100g": {
      "calories": 266,
      "protein": 11.0,
      "carbs": 33.0,
      "fat": 10.0
    }
  },
  "burger": { ... },
  "salad": { ... }
}
```

**Pros:**
- ✅ Fast (no API call needed)
- ✅ Reliable (always works offline)
- ✅ Consistent data

**Cons:**
- ⚠️ Manual work to create mapping
- ⚠️ Limited to pre-defined foods

### Option 2: Real-time API (Flexible)

Query USDA API setiap kali ada food baru:

**Pros:**
- ✅ Support any food
- ✅ Always up-to-date data
- ✅ No manual mapping

**Cons:**
- ⚠️ Requires internet
- ⚠️ Slower (network latency)
- ⚠️ Rate limits

### Option 3: Hybrid (Best!)

1. Check cache first (food_mapping.json)
2. If not found, query USDA API
3. Save to cache for future

**Benefits:** Fast + Flexible!

---

## 📝 Data Types in USDA

USDA memiliki beberapa tipe data:

1. **Foundation** - Basic ingredients (best for us!)
2. **SR Legacy** - Standard Reference (scientific data)
3. **Branded** - Commercial products (McDonald's, etc.)
4. **Survey (FNDDS)** - Survey foods

**Recommendation:** Use **Foundation** or **SR Legacy** untuk consistency.

---

## ⚡ Performance Tips

### 1. Use Caching
```python
# Save to JSON after first API call
# Load from JSON for subsequent requests
```

### 2. Batch Requests
```python
# Instead of:
get_nutrition("pizza")
get_nutrition("burger") 
get_nutrition("salad")

# Do:
get_multiple_nutrition(["pizza", "burger", "salad"])
```

### 3. Set Timeouts
```python
response = requests.get(url, timeout=5)  # Fail fast
```

### 4. Handle Errors Gracefully
```python
try:
    nutrition = get_from_usda(food)
except:
    nutrition = DEFAULT_VALUES  # Fallback
```

---

## 🚨 Rate Limits

**Without API Key:**
- 1,000 requests/hour
- Shared dengan semua users

**With API Key:**
- 10,000 requests/hour
- Dedicated untuk kamu

**Best Practice:**
- Pre-map 20-30 common foods
- Use API for unknown foods only
- Cache all results

---

## 🧪 Testing

File `test_usda_api.py` sudah include:

```powershell
cd backend
python test_usda_api.py
```

**Tests:**
1. ✅ Search for pizza
2. ✅ Get detailed food info
3. ✅ Create mapping for 8 common foods
4. ✅ Save to `food_mapping.json`

**Output file:** `backend/food_mapping.json`

---

## 📖 Example Queries

### Search Pizza
```
https://api.nal.usda.gov/fdc/v1/foods/search?query=pizza
```

### Search Chicken
```
https://api.nal.usda.gov/fdc/v1/foods/search?query=chicken%20breast
```

### Get Specific Food
```
https://api.nal.usda.gov/fdc/v1/food/172041
```

### Filter by Data Type
```
https://api.nal.usda.gov/fdc/v1/foods/search?query=banana&dataType=Foundation
```

---

## 🎯 For NutriScan Project

### Workflow:

1. **Model predicts:** "pizza" (from Food-101)
2. **Backend looks up:** nutrition_service.get_nutrition("pizza")
3. **Check cache:** food_mapping.json
4. **If not cached:** Query USDA API
5. **Return:** nutrition per 100g
6. **Frontend:** Display + calculate with portion size

### Implementation Steps:

1. ✅ Run `test_usda_api.py` to create mapping
2. ✅ Copy `food_mapping.json` to backend
3. Create `services/nutrition_service.py`
4. Use in `main.py` predict endpoint
5. Test with frontend!

---

## 🔗 Resources

- **API Docs:** https://fdc.nal.usda.gov/api-guide.html
- **API Key Signup:** https://fdc.nal.usda.gov/api-key-signup.html
- **Data Types:** https://fdc.nal.usda.gov/data-documentation.html
- **Search Foods:** https://fdc.nal.usda.gov/fdc-app.html

---

## ✅ Summary

**To get nutrition data from USDA:**

1. ✅ **No API key needed** untuk testing (DEMO_KEY works!)
2. ✅ **Get API key** untuk production (10,000 req/hour)
3. ✅ **Run test script** untuk buat mapping (`test_usda_api.py`)
4. ✅ **Use mapping** di backend untuk fast lookup
5. ✅ **Query API** untuk unknown foods (with caching)

**Result:** Reliable, free, comprehensive nutrition data! 🎉

---

**Last Updated:** 2026-12-14  
**Status:** ✅ Tested and working!
