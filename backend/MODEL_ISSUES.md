# Model Integration Issues

## Current Problem

⚠️ **Model and Nutrition Database Mismatch**

- **Model**: SegFormer trained on 104 food classes
- **Nutrition DB**: Only 36 foods with nutrition data
- **Result**: No proper mapping between model predictions and nutrition database

## Current Workaround

The API is using a **color-based heuristic** as a temporary solution:
- Analyzes dominant colors in the image
- Makes educated guess based on color patterns
- Returns nutrition data from available foods

**This is NOT a proper ML prediction** - it's a placeholder to allow frontend testing.

## Proper Solutions

### Option 1: Get Class Mapping File ✅ RECOMMENDED

Create a JSON file mapping model class IDs to nutrition DB keys:

```json
// backend/models/class_mapping.json
{
  "0": "egg",
  "1": "apple",
  "2": "banana",
  "15": "white_rice",
  "23": "fried_chicken",
  ...
}
```

**To implement:**
1. Find out what dataset was used to train `model_foodseg(1).pth`
2. Get the class labels/names from training
3. Create mapping file
4. Update `main.py` to use proper mapping

### Option 2: Retrain Model

Train a new SegFormer model with exactly 36 classes matching `nutrition_db.json`:

```python
# Classes should match nutrition_db.json keys
classes = ["egg", "apple", "avocado", "banana", ...]  # 36 classes

model = SegformerForSemanticSegmentation.from_pretrained(
    "nvidia/mit-b0",
    num_labels=36,  # Match nutrition DB
    id2label={i: label for i, label in enumerate(classes)},
    label2id={label: i for i, label in enumerate(classes)}
)
```

### Option 3: Expand Nutrition Database

Add nutrition data for all 104 model classes:
- Research each food class
- Add entries to `nutrition_db.json`
- Requires knowing what the 104 classes are

## Impact

**What works:**
- ✅ Frontend UI/UX fully functional
- ✅ Image upload and display
- ✅ Nutrition calculations
- ✅ Meal history
- ✅ API endpoints

**What doesn't work:**
- ❌ Accurate food recognition
- ❌ ML model predictions
- ❌ Confidence scores are fake

## Next Steps

1. **Identify model source**: Where did `model_foodseg(1).pth` come from?
2. **Get class labels**: What are the 104 classes?
3. **Create mapping**: Link model classes to nutrition DB
4. **Replace heuristic**: Remove color-based workaround
5. **Test properly**: Verify predictions with real images

## Questions to Answer

- [ ] Who trained this model?
- [ ] What dataset was used?
- [ ] Is there documentation for the 104 classes?
- [ ] Can we get a proper class mapping file?
- [ ] Or should we retrain with 36 classes?

## Code Location

Temporary workaround is in:
- `backend/main.py` - `predict_food()` function
- Look for comment: "Using color-based heuristic"

Replace this function once proper solution is implemented.
