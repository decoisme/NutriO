# System Architecture — NutriScan

**Version:** 1.0  
**Date:** 2026-12-14  
**Status:** Initial design

---

## 1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                 │
│                     (Web Browser)                            │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            │ HTTPS
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                    FRONTEND (React/HTML)                     │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Upload    │  │  Calibration │  │    Meal      │      │
│  │   Screen    │  │    Panel     │  │   History    │      │
│  └─────────────┘  └──────────────┘  └──────────────┘      │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            │ REST API (JSON)
                            │
┌───────────────────────────▼─────────────────────────────────┐
│                   BACKEND (FastAPI)                          │
│  ┌────────────────────────────────────────────────────┐    │
│  │              API ENDPOINTS                          │    │
│  │  • POST /predict         (food recognition)        │    │
│  │  • POST /calibrate       (portion adjustment)      │    │
│  │  • GET  /nutrition/{id}  (nutritional data)        │    │
│  │  • POST /meals           (log meal)                │    │
│  │  • GET  /meals           (get history)             │    │
│  └────────────────────────────────────────────────────┘    │
│                           │                                  │
│         ┌─────────────────┼─────────────────┐              │
│         │                 │                 │              │
│         ▼                 ▼                 ▼              │
│  ┌─────────────┐  ┌─────────────┐  ┌──────────────┐     │
│  │   ML Model  │  │  Nutrition  │  │   Database   │     │
│  │  Inference  │  │     API     │  │   Service    │     │
│  │   Service   │  │  Integration│  │              │     │
│  └─────────────┘  └─────────────┘  └──────────────┘     │
└───────────────────────────┬─────────────────────────────────┘
                            │
                 ┌──────────┴──────────┐
                 │                     │
                 ▼                     ▼
        ┌─────────────────┐   ┌──────────────────┐
        │   ML Model      │   │   PostgreSQL     │
        │   (.pth/.h5)    │   │    Database      │
        │                 │   │                  │
        │  ResNet50 or    │   │  • Users         │
        │  EfficientNet   │   │  • Meals         │
        │                 │   │  • Predictions   │
        └─────────────────┘   └──────────────────┘
```

---

## 2. Component Descriptions

### 2.1 Frontend (Client)

**Technology:** React (or HTML/CSS/JS)  
**Responsibility:** User interface and experience

**Components:**
1. **Upload Screen**
   - File input with drag-and-drop
   - Image preview
   - Loading states
   - Error handling

2. **Results Display**
   - Food name and confidence score
   - Nutritional information card
   - Alternative suggestions (top-3)
   - Action buttons (calibrate, save, retry)

3. **Calibration Panel**
   - Reference object selector
   - Dimension input
   - Portion size slider
   - Live nutritional updates

4. **Meal History**
   - List/table of logged meals
   - Date filtering
   - Detail view
   - Delete functionality

**Key Files:**
```
frontend/
├── src/
│   ├── components/
│   │   ├── UploadForm.jsx
│   │   ├── ResultsCard.jsx
│   │   ├── CalibrationPanel.jsx
│   │   └── MealHistory.jsx
│   ├── services/
│   │   └── api.js (API client)
│   ├── App.jsx
│   └── index.js
├── public/
└── package.json
```

---

### 2.2 Backend (Server)

**Technology:** FastAPI (Python)  
**Responsibility:** Business logic, API endpoints, ML inference coordination

**API Endpoints:**

#### POST /api/predict
Upload food image and get prediction.

**Request:**
```json
{
  "image": "<base64_encoded_image>" // or multipart/form-data
}
```

**Response:**
```json
{
  "success": true,
  "prediction": {
    "food_name": "pizza",
    "confidence": 0.92,
    "food_id": "101_pizza",
    "alternatives": [
      {"food_name": "flatbread", "confidence": 0.05},
      {"food_name": "focaccia", "confidence": 0.02}
    ]
  },
  "nutrition_per_100g": {
    "calories": 266,
    "protein": 11.0,
    "carbs": 33.0,
    "fat": 10.0
  },
  "estimated_portion_g": 150
}
```

#### POST /api/calibrate
Adjust portion size using calibration data.

**Request:**
```json
{
  "food_id": "101_pizza",
  "reference_object": "coin",
  "reference_size_mm": 24,
  "reference_pixels": 85,
  "food_area_pixels": 12000
}
```

**Response:**
```json
{
  "success": true,
  "calibrated_portion_g": 180,
  "nutrition_total": {
    "calories": 479,
    "protein": 19.8,
    "carbs": 59.4,
    "fat": 18.0
  }
}
```

#### GET /api/nutrition/{food_id}
Get detailed nutritional information for a food item.

#### POST /api/meals
Log a meal to history.

**Request:**
```json
{
  "food_name": "pizza",
  "food_id": "101_pizza",
  "portion_g": 180,
  "nutrition": {...},
  "timestamp": "2026-12-14T12:30:00Z"
}
```

#### GET /api/meals
Retrieve meal history (optionally filtered by date).

**Key Files:**
```
backend/
├── main.py                 # FastAPI app entry point
├── routers/
│   ├── predict.py          # Prediction endpoints
│   ├── nutrition.py        # Nutrition endpoints
│   └── meals.py            # Meal logging endpoints
├── services/
│   ├── ml_service.py       # ML inference wrapper
│   ├── nutrition_service.py # Nutrition API integration
│   └── calibration_service.py # Calibration logic
├── models/
│   └── schemas.py          # Pydantic models
├── database/
│   ├── connection.py       # DB connection
│   └── crud.py             # Database operations
└── requirements.txt
```

---

### 2.3 ML Model Inference Service

**Technology:** PyTorch or TensorFlow  
**Responsibility:** Load model, preprocess images, run inference

**Flow:**
1. Receive image from API endpoint
2. Preprocess: Resize to 224x224, normalize, convert to tensor
3. Run model inference
4. Post-process: Extract top-k predictions with confidence scores
5. Return predictions to API layer

**Key Functions:**
```python
# ml/inference/model_service.py

class FoodClassifier:
    def __init__(self, model_path, class_names):
        self.model = load_model(model_path)
        self.class_names = class_names
        self.transform = get_transform()
    
    def predict(self, image):
        """
        Args:
            image: PIL Image or numpy array
        Returns:
            predictions: List of (class_name, confidence) tuples
        """
        # Preprocess
        input_tensor = self.transform(image).unsqueeze(0)
        
        # Inference
        with torch.no_grad():
            output = self.model(input_tensor)
            probabilities = F.softmax(output, dim=1)
        
        # Get top-k
        top_k = torch.topk(probabilities, k=3)
        predictions = [
            (self.class_names[idx], prob.item())
            for idx, prob in zip(top_k.indices[0], top_k.values[0])
        ]
        
        return predictions
```

---

### 2.4 Nutritional Database Integration

**Options:**
1. **USDA FoodData Central API** (free, comprehensive)
2. **Nutritionix API** (freemium, good coverage)
3. **Local database** (CSV/JSON from public data)

**Approach:**
- Maintain mapping from model's food classes to nutritional database IDs
- Cache frequently requested items
- Provide fallback default values if API unavailable

**Example Mapping:**
```json
{
  "pizza": {
    "usda_id": "174987",
    "name": "Pizza, cheese, regular crust",
    "nutrition_per_100g": {
      "calories": 266,
      "protein": 11.0,
      "carbs": 33.0,
      "fat": 10.0
    }
  }
}
```

---

### 2.5 Database Schema

**Technology:** PostgreSQL or SQLite

**Tables:**

#### users (optional — if implementing user accounts)
```sql
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### meals
```sql
CREATE TABLE meals (
    meal_id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(user_id),  -- nullable if no auth
    food_name VARCHAR(100) NOT NULL,
    food_id VARCHAR(50),
    portion_g FLOAT,
    calories FLOAT,
    protein FLOAT,
    carbs FLOAT,
    fat FLOAT,
    confidence FLOAT,
    is_calibrated BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### predictions_log (optional — for analytics)
```sql
CREATE TABLE predictions_log (
    log_id SERIAL PRIMARY KEY,
    food_predicted VARCHAR(100),
    confidence FLOAT,
    image_hash VARCHAR(64),  -- for deduplication
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 3. Data Flow

### 3.1 Food Recognition Flow

```
User uploads image
      │
      ▼
Frontend sends image to /api/predict
      │
      ▼
Backend receives image
      │
      ├─► Validate image (format, size)
      │
      ▼
ML Service preprocesses image
      │
      ▼
Model inference (food classification)
      │
      ▼
Post-process results (top-k predictions)
      │
      ▼
Nutrition Service looks up nutritional data
      │
      ▼
Backend formats response
      │
      ▼
Frontend displays results
```

### 3.2 Calibration Flow

```
User opens calibration panel
      │
      ▼
User selects reference object & enters size
      │
      ▼
Frontend calculates pixel ratio (optional: backend does this)
      │
      ▼
POST /api/calibrate with reference data
      │
      ▼
Backend calculates scale factor
      │
      ▼
Estimates actual food portion size
      │
      ▼
Adjusts nutritional values proportionally
      │
      ▼
Returns calibrated nutrition
      │
      ▼
Frontend updates display
```

### 3.3 Meal Logging Flow

```
User clicks "Save Meal"
      │
      ▼
POST /api/meals with meal data
      │
      ▼
Backend validates data
      │
      ▼
Insert into database
      │
      ▼
Return success confirmation
      │
      ▼
Frontend shows confirmation & updates history
```

---

## 4. Technology Stack Summary

| Layer | Technology | Justification |
|-------|-----------|---------------|
| **Frontend** | React (or HTML/CSS/JS) | Component-based, modern, good developer experience |
| **Backend** | FastAPI (Python) | Fast, automatic API docs, easy ML integration |
| **ML Framework** | PyTorch | Flexible, good pretrained models, research-friendly |
| **Model** | ResNet50 / EfficientNet | Proven architectures, good accuracy/speed tradeoff |
| **Database** | PostgreSQL | Reliable, feature-rich, good for structured data |
| **Image Processing** | Pillow, OpenCV | Standard Python libraries for image manipulation |
| **HTTP Client** | Axios (frontend) | Clean API, good error handling |
| **Styling** | Tailwind CSS | Utility-first, responsive, fast development |
| **Hosting** | Render / Railway | Free tier, easy deployment, Python support |

---

## 5. Calibration System Design

### 5.1 Reference Object Options

| Object | Known Dimension | Availability | Accuracy |
|--------|----------------|--------------|----------|
| **Coin** | 20-25mm diameter | High | Good |
| **Credit Card** | 85.6 × 53.98mm | High | Excellent |
| **Hand** | ~7-10cm width (varies) | Very High | Fair |
| **Plate** | User-measured diameter | Medium | Good |
| **Manual Input** | User enters weight | High | Best (if user knows) |

### 5.2 Calibration Algorithm (Simplified)

```python
def calibrate_portion(
    reference_object_type: str,
    reference_size_real: float,  # mm or cm
    reference_size_pixels: float,
    food_area_pixels: float,
    food_density: float = 0.6  # g/cm³, varies by food
) -> float:
    """
    Estimate food portion weight using reference object calibration.
    
    Returns:
        Estimated weight in grams
    """
    # Calculate pixels per mm
    pixels_per_mm = reference_size_pixels / reference_size_real
    
    # Estimate food area in real-world units (mm²)
    food_area_mm2 = food_area_pixels / (pixels_per_mm ** 2)
    
    # Estimate food volume (assuming average thickness)
    # This is a rough approximation!
    avg_thickness_mm = 20  # Adjust per food type
    food_volume_mm3 = food_area_mm2 * avg_thickness_mm
    
    # Convert to cm³ and estimate weight
    food_volume_cm3 = food_volume_mm3 / 1000
    estimated_weight_g = food_volume_cm3 * food_density
    
    return estimated_weight_g
```

**Note:** This is a simplified algorithm. Real implementation would:
- Use food-specific density values
- Consider 3D shape (not just area × thickness)
- Allow user adjustments
- Learn from user feedback

### 5.3 Calibration UI Flow

```
┌─────────────────────────────────────────┐
│  Food detected: Pizza (92% confidence)  │
│  Estimated: 150g                        │
│                                         │
│  Calories: 399 | Protein: 16.5g         │
│  Carbs: 49.5g  | Fat: 15g              │
│                                         │
│  ┌────────────────────────────────┐    │
│  │ [Calibrate Portion Size]       │    │  ◄─ User clicks
│  └────────────────────────────────┘    │
└─────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│  Calibration Panel                      │
│                                         │
│  Reference Object: [Coin ▼]            │
│  Coin Diameter: [24] mm                │
│                                         │
│  Or manually enter portion:            │
│  Weight: [___] g                       │
│                                         │
│  ┌──────────┐  ┌──────────┐           │
│  │ Apply    │  │ Cancel   │           │
│  └──────────┘  └──────────┘           │
└─────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────┐
│  Food: Pizza (Calibrated ✓)            │
│  Portion: 180g                          │
│                                         │
│  Calories: 479 | Protein: 19.8g         │
│  Carbs: 59.4g  | Fat: 18g              │
│                                         │
│  ┌────────────────────────────────┐    │
│  │ [Save to Meal Log]             │    │
│  └────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

---

## 6. Non-Functional Requirements

### 6.1 Performance
- **Response Time:** < 3 seconds end-to-end
- **Model Inference:** < 2 seconds
- **Concurrent Users:** Handle 10 simultaneous requests

### 6.2 Security
- **Input Validation:** Reject invalid image formats, size limits
- **API Rate Limiting:** Prevent abuse
- **No PII Storage:** Don't store food images after processing (unless user opts in)
- **SQL Injection Prevention:** Use parameterized queries

### 6.3 Scalability
- **Model Loading:** Load once at startup, reuse for all requests
- **Database Connection Pooling:** Efficient DB connections
- **Caching:** Cache nutritional data for frequent foods

### 6.4 Reliability
- **Error Handling:** Graceful degradation if model fails
- **Fallback:** Provide manual food entry if recognition fails
- **Logging:** Log errors for debugging

---

## 7. Deployment Architecture

```
┌────────────────────────────────────────────────┐
│              Cloud Platform                    │
│            (Render / Railway)                  │
│                                                │
│  ┌──────────────────────────────────────┐    │
│  │   Frontend (Static Files)            │    │
│  │   Served via CDN or same server      │    │
│  └──────────────────────────────────────┘    │
│                                                │
│  ┌──────────────────────────────────────┐    │
│  │   Backend (FastAPI Container)        │    │
│  │   • Python 3.10+                     │    │
│  │   • ML Model loaded in memory        │    │
│  │   • API endpoints                    │    │
│  └──────────────────────────────────────┘    │
│                                                │
│  ┌──────────────────────────────────────┐    │
│  │   PostgreSQL Database                │    │
│  │   (Managed service or container)     │    │
│  └──────────────────────────────────────┘    │
└────────────────────────────────────────────────┘
```

---

## 8. Future Enhancements (Out of Scope for Phase 1)

- Multi-food detection in single image
- Real-time video stream processing
- Mobile native apps (iOS, Android)
- Automatic reference object detection
- Personalized recommendations
- Social features (meal sharing)
- Integration with fitness trackers
- Detailed micronutrient analysis

---

## 9. Risk Mitigation in Architecture

| Risk | Architectural Mitigation |
|------|-------------------------|
| Model inference slow | Use lightweight model (MobileNet), optimize preprocessing, cache results |
| Calibration too complex | Make it optional, provide good default estimates, manual override |
| Nutritional API unavailable | Cache common foods, local fallback database |
| High server costs | Use free tiers, optimize model size, efficient image handling |
| Poor mobile UX | Responsive design, mobile-first approach, touch-friendly UI |

---

**Next Steps:**
1. Validate this architecture with team
2. Create detailed API specification (OpenAPI/Swagger)
3. Design database schema in detail
4. Create UI wireframes
5. Set up development environment

**Last Updated:** 2026-12-14
