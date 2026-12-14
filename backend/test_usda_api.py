"""
Test script untuk USDA FoodData Central API
Run: python test_usda_api.py
"""

import requests
import json

# API Key dari USDA
API_KEY = "tKkJH8CqbcHDWjz6JrW7k7mTRkft6pc7H8Gg6gzT"

BASE_URL = "https://api.nal.usda.gov/fdc/v1"

def search_food(query: str):
    """Search for food items"""
    print(f"\n🔍 Searching for: {query}")
    
    url = f"{BASE_URL}/foods/search"
    params = {
        "query": query,
        "api_key": API_KEY,
        "pageSize": 5,  # Get 5 results
        "dataType": ["Foundation", "SR Legacy"]  # Basic foods only
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        foods = data.get("foods", [])
        
        if not foods:
            print("❌ No foods found!")
            return
        
        print(f"✅ Found {len(foods)} results:\n")
        
        for i, food in enumerate(foods, 1):
            print(f"{i}. {food.get('description', 'N/A')}")
            print(f"   FDC ID: {food.get('fdcId', 'N/A')}")
            
            # Get nutrients
            nutrients = food.get("foodNutrients", [])
            nutrition = extract_nutrition(nutrients)
            
            print(f"   Nutrition per 100g:")
            print(f"   - Calories: {nutrition.get('calories', 0)} kcal")
            print(f"   - Protein: {nutrition.get('protein', 0)} g")
            print(f"   - Carbs: {nutrition.get('carbs', 0)} g")
            print(f"   - Fat: {nutrition.get('fat', 0)} g")
            print()
        
        return foods[0]  # Return first result
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def get_food_details(fdc_id: int):
    """Get detailed info for specific food"""
    print(f"\n📊 Getting details for FDC ID: {fdc_id}")
    
    url = f"{BASE_URL}/food/{fdc_id}"
    params = {"api_key": API_KEY}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        print(f"✅ Food: {data.get('description', 'N/A')}")
        
        nutrients = data.get("foodNutrients", [])
        print(f"\n📋 All Nutrients ({len(nutrients)} total):")
        
        for nutrient in nutrients[:20]:  # Show first 20
            name = nutrient.get("nutrient", {}).get("name", "N/A")
            value = nutrient.get("amount", 0)
            unit = nutrient.get("nutrient", {}).get("unitName", "")
            print(f"   - {name}: {value} {unit}")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

def extract_nutrition(nutrients):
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
        elif "Total lipid" in name or "Fat, total" in name:
            nutrition["fat"] = round(value, 1)
    
    return nutrition

def create_food_mapping():
    """Create mapping for common foods"""
    print("\n🗺️ Creating food mapping for NutriScan...\n")
    
    common_foods = [
        "pizza",
        "hamburger", 
        "salad",
        "rice",
        "chicken breast",
        "french fries",
        "apple",
        "banana"
    ]
    
    mapping = {}
    
    for food in common_foods:
        result = search_food(food)
        if result:
            fdc_id = result.get("fdcId")
            description = result.get("description")
            nutrients = result.get("foodNutrients", [])
            nutrition = extract_nutrition(nutrients)
            
            mapping[food] = {
                "usda_id": str(fdc_id),
                "name": description,
                "nutrition_per_100g": nutrition
            }
    
    # Save to JSON
    with open("food_mapping.json", "w") as f:
        json.dump(mapping, f, indent=2)
    
    print(f"\n✅ Mapping saved to food_mapping.json!")
    print(f"📝 Total foods mapped: {len(mapping)}")
    
    return mapping

if __name__ == "__main__":
    print("=" * 60)
    print("🍎 USDA FoodData Central API Test")
    print("=" * 60)
    
    # Test 1: Search for pizza
    pizza = search_food("pizza")
    
    # Test 2: Get detailed info
    if pizza:
        fdc_id = pizza.get("fdcId")
        get_food_details(fdc_id)
    
    # Test 3: Create food mapping
    print("\n" + "=" * 60)
    mapping = create_food_mapping()
    
    print("\n" + "=" * 60)
    print("✅ All tests complete!")
    print("=" * 60)
