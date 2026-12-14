# Problem Formulation — NutriScan

**Project Title:** NutriScan — AI-Powered Nutritional Scanner  
**Domain:** Health & Nutrition Technology  
**Status:** Initial formulation (awaiting lecturer approval)  
**Date:** 2026-12-14

---

## 1. Problem Statement

### Background

Tracking nutritional intake accurately is essential for maintaining a healthy diet, managing medical conditions (diabetes, obesity, heart disease), and achieving fitness goals. However, current methods for tracking nutrition are:

- **Time-consuming:** Manual entry of food items and portions takes 5-10 minutes per meal
- **Error-prone:** Users often misestimate portion sizes by 20-50%
- **Inconsistent:** 70% of users abandon food tracking apps within the first month
- **Frustrating:** Searching through databases of thousands of food items is tedious

### Evidence

- **Market validation:** MyFitnessPal has 200M+ users, showing clear demand
- **Health impact:** Poor dietary habits contribute to 11M deaths globally per year (The Lancet, 2019)
- **User pain point:** "Food logging is the #1 barrier to consistent diet tracking" (nutrition app user surveys)
- **Technology gap:** Most apps still rely on manual entry; image recognition is limited

### Problem Description

**People need a fast, accurate way to understand the nutritional content of their meals without manual data entry. Current solutions require tedious manual input, leading to low adherence and inaccurate tracking.**

---

## 2. Target Users

### Primary Users

**Who:** Health-conscious individuals aged 18-45  
**Characteristics:**
- Own smartphones
- Interested in tracking diet for health, fitness, or weight management
- Frustrated with manual food logging
- Basic understanding of nutrition (calories, macros)

**Current Behavior:**
- Use manual food logging apps (MyFitnessPal, Yazio, Cronometer)
- Often abandon tracking after 2-4 weeks
- Underestimate portions or skip logging "small" items

**Pain Points:**
- Takes too long to log meals
- Difficulty estimating portion sizes
- Food database searches are tedious
- Lose motivation when tracking feels like a chore

### Secondary Users

**Who:** People with medical conditions requiring dietary monitoring  
**Examples:** Diabetes patients tracking carbs, kidney disease patients monitoring protein/sodium  
**Relationship:** Need more accurate tracking for health management

---

## 3. Project Objectives

### Overall Goal

Develop an AI-powered web application that uses computer vision to automatically identify food items from photos and provide detailed nutritional information, with a calibration system to improve portion estimation accuracy.

### Specific Objectives

1. **Build a food recognition model** that can identify at least 20 common food categories with ≥85% accuracy
2. **Estimate nutritional content** (calories, protein, carbs, fat) for recognized food items
3. **Implement portion size estimation** using reference objects for calibration
4. **Create a user-friendly web interface** for photo upload and nutrition display
5. **Develop a calibration panel** to improve estimation accuracy
6. **Provide meal history tracking** to monitor dietary patterns over time

### Success Criteria

**Technical:**
- Food classification accuracy ≥ 85% on validation set
- Inference time < 3 seconds per image
- Nutritional estimation within ±20% of actual values (when calibrated)

**User Experience:**
- Food logging time reduced from 5 minutes to < 30 seconds
- User can complete a food scan in max 3 clicks
- Calibration process takes < 1 minute

**Application:**
- End-to-end workflow functional (upload → detection → nutrition display)
- Responsive design works on mobile and desktop
- Handles common failure cases gracefully (blurry images, unknown foods)

---

## 4. Research Questions

1. How accurately can we estimate portion sizes from 2D images without depth information?
2. What is the optimal calibration method for improving portion estimation?
3. How do different lighting conditions affect food recognition accuracy?
4. Can we achieve acceptable accuracy with a lightweight model for faster inference?

---

## 5. Scope

### In Scope

**Core Features:**
- ✅ Image upload interface (web-based, mobile-responsive)
- ✅ Food classification model (CNN-based)
- ✅ Nutritional information display (calories, protein, carbs, fat)
- ✅ Calibration panel for portion size improvement
- ✅ Basic meal history/log
- ✅ Support for 20-30 common food categories

**Calibration Features:**
- ✅ Reference object calibration (e.g., coin, credit card, hand)
- ✅ Manual portion size adjustment
- ✅ Calibration factor saving per user

**Technical:**
- ✅ Image preprocessing pipeline
- ✅ Model training and evaluation
- ✅ REST API for inference
- ✅ Frontend web application
- ✅ Database for user data and meal logs

### Out of Scope

**Explicitly NOT included:**
- ❌ Real-time video stream processing (only single image uploads)
- ❌ Multi-food detection in one image (Phase 1 focus: single food item)
- ❌ Detailed micronutrient analysis (vitamins, minerals) beyond basic macros
- ❌ Personalized diet recommendations or meal planning
- ❌ Barcode scanning for packaged foods
- ❌ Recipe recognition or cooking instructions
- ❌ Social features (sharing, community, challenges)
- ❌ Integration with fitness trackers or health apps
- ❌ Native mobile apps (web-only for now)
- ❌ 3D depth sensing or AR measurement

**Rationale:**
Focus on core value proposition first. Additional features can be added in future iterations after validating the base concept.

---

## 6. Requirements

### Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|----|-------------|----------|---------------------|
| FR-001 | User can upload a food image | Must-have | File upload works for JPEG/PNG up to 10MB |
| FR-002 | System identifies food category | Must-have | Returns top prediction with confidence score |
| FR-003 | System displays nutritional info | Must-have | Shows calories, protein, carbs, fat per 100g |
| FR-004 | User can calibrate portion size | Must-have | Calibration panel allows reference object selection |
| FR-005 | User can manually adjust portions | Must-have | Slider/input to adjust serving size |
| FR-006 | System saves meal to history | Must-have | Meal logged with timestamp and nutrition |
| FR-007 | User can view meal history | Should-have | List of past meals with dates |
| FR-008 | System handles unknown foods | Must-have | Returns "unknown" with confidence < 60% |
| FR-009 | System provides alternative suggestions | Should-have | Shows top-3 predictions when confidence < 90% |
| FR-010 | User receives portion estimation | Should-have | Estimates serving size using image analysis |

### Non-Functional Requirements

| ID | Requirement | Metric | Target |
|----|-------------|--------|--------|
| NFR-001 | Inference Performance | Response time | < 3s from upload to result |
| NFR-002 | Model Accuracy | Top-1 accuracy | ≥ 85% on test set |
| NFR-003 | Model Accuracy | Top-3 accuracy | ≥ 95% on test set |
| NFR-004 | Usability | Mobile responsiveness | Works on 320px+ screen width |
| NFR-005 | Availability | Uptime during demo | > 99% |
| NFR-006 | Scalability | Concurrent users | Handle 10 simultaneous requests |
| NFR-007 | Security | Data privacy | No storage of food images after processing |
| NFR-008 | Accessibility | WCAG compliance | Basic compliance (alt text, keyboard nav) |

### AI/ML Specific Requirements

**Model Requirements:**
- Minimum top-1 accuracy: 85%
- Minimum top-3 accuracy: 95%
- Maximum inference latency: 2 seconds (model only)
- Maximum model size: 200MB (for reasonable deployment)
- Confidence threshold: Reject predictions < 60% confidence

**Data Requirements:**
- Minimum dataset size: 10,000 images total (500+ per class)
- Minimum classes: 20 food categories
- Data quality: Clear, well-lit images; varied angles and plating styles
- Data split: 70% train, 15% validation, 15% test

**Explainability:**
- Display confidence scores
- Show top-3 predictions when primary is uncertain
- Allow user feedback on incorrect predictions

---

## 7. Constraints

### Technical Constraints

- **Computation:** Limited to CPU inference for deployment (no GPU required for production)
- **Image input:** 2D images only (no depth sensor, no 3D scanning)
- **Platform:** Web-only (no native mobile apps in scope)
- **Dataset:** Must use publicly available datasets (no budget for data collection/annotation)

### Resource Constraints

- **Time:** Approximately 8-10 weeks for full implementation
- **Team size:** 3-5 students with varying ML/web dev experience
- **Budget:** $0 (use free tiers of cloud services, public datasets, open-source tools)
- **Hardware:** Limited GPU access (use Google Colab, university resources, or personal GPUs)

### Time Constraints

- **Project deadline:** TBD (to be filled based on course schedule)
- **Milestone 1 (Dataset + Model):** Week 4
- **Milestone 2 (Basic App):** Week 6
- **Milestone 3 (Calibration + Polish):** Week 8
- **Final Testing + Docs:** Week 10

### Legal/Ethical Constraints

- **Dataset licensing:** Must use datasets with academic/commercial-friendly licenses
- **User privacy:** No storage of personal food images without consent
- **Nutritional claims:** Include disclaimer that estimates are approximate, not medical advice
- **Accessibility:** Ensure app is usable by people with disabilities
- **Bias:** Test model on diverse food types (various cuisines, preparation styles)

---

## 8. Assumptions

1. **Dataset availability:** Food-101 or similar datasets are accessible and sufficient
2. **User behavior:** Users are willing to upload clear, single-food images for best results
3. **Calibration adoption:** Users will use calibration feature when available
4. **Network access:** Users have stable internet connection for image upload
5. **Device capability:** Users have smartphones/computers with camera or image files
6. **Nutritional database:** USDA FoodData Central or similar API is available and free
7. **Image quality:** Most user photos will be reasonably well-lit and in-focus

---

## 9. Dependencies

### External Dependencies

- **Dataset:** Food-101, UECFOOD-256, or similar public food image dataset
- **Nutritional API:** USDA FoodData Central API or similar (free tier)
- **Cloud hosting:** Render, Heroku, Railway, or similar (free tier acceptable)
- **ML framework:** PyTorch or TensorFlow with pretrained models (ResNet, EfficientNet)

### Internal Dependencies

- **Model completion:** App depends on trained model being available
- **API development:** Frontend depends on backend API being functional
- **Database setup:** Meal logging depends on database schema being designed
- **Team coordination:** Integration depends on agreed API contracts between ML and web teams

---

## 10. Risks

[See detailed risk register: `docs/risk-register.md`]

**Top 5 Risks:**

1. **Dataset mismatch (High):** Public datasets may not include Indonesian/local foods
   - *Mitigation:* Start with international foods, consider augmentation or limited custom collection

2. **Portion size estimation inaccuracy (High):** 2D images lack depth information
   - *Mitigation:* Implement calibration system, focus on relative sizes, set user expectations

3. **Model overfitting (Medium):** Limited dataset variety could reduce generalization
   - *Mitigation:* Use data augmentation, regularization, pretrained models, proper validation

4. **Integration complexity (Medium):** ML model and web app integration could be challenging
   - *Mitigation:* Define clear API contract early, test inference separately, use vertical slice

5. **User adoption barriers (Low-Medium):** Calibration may be perceived as tedious
   - *Mitigation:* Make calibration optional, provide good defaults, quick tutorial

---

## 11. AI Model Objectives (Separate from Application)

**Model Task:** Multi-class image classification  

**Model Input:** 
- RGB image (food photo)
- Size: 224x224 or 299x299 pixels (standard CNN input)
- Format: JPEG or PNG
- Single food item (centered, clear view)

**Model Output:**
- Primary prediction: Class label (e.g., "pizza", "salad", "rice")
- Confidence score: 0-100%
- Top-3 predictions: Alternative suggestions with confidence

**Model Success Metric:**
- **Primary:** Top-1 accuracy ≥ 85% on test set
- **Secondary:** Top-3 accuracy ≥ 95% on test set
- **Operational:** Inference time < 2 seconds (model only)

**Baseline to Beat:**
- Random guessing: ~5% accuracy (20 classes)
- Simple CNN from scratch: ~60-70% accuracy (expected)
- **Target:** Fine-tuned pretrained model: ≥ 85% accuracy

---

## 12. Evaluation Plan

### Model Evaluation

**Metrics:**
- **Classification:** Accuracy, Precision, Recall, F1-score (per class and macro-average)
- **Confusion Matrix:** Identify commonly confused food pairs
- **Top-k Accuracy:** Top-3 and Top-5 accuracy
- **Confidence calibration:** Compare predicted confidence to actual accuracy

**Methodology:**
1. Train/validation/test split (70/15/15)
2. Evaluate on held-out test set (never used for training/tuning)
3. Per-class analysis to identify weak categories
4. Error analysis: Review misclassified examples
5. Cross-validation if time permits

**Success Criteria:**
- Test accuracy ≥ 85%
- No single class with F1-score < 70%
- Model performs reasonably across various food types

### Application Evaluation

**Metrics:**
- **Performance:** Page load time, inference response time
- **Usability:** Task completion rate, time-to-result
- **Accuracy:** User-reported correctness of predictions
- **Calibration effectiveness:** Improvement in portion accuracy with calibration

**Methodology:**
1. **Unit testing:** Test individual components (upload, API, database)
2. **Integration testing:** Test end-to-end workflow
3. **System testing:** Test complete application under realistic conditions
4. **User acceptance testing:** Team members and volunteers test real scenarios

**Success Criteria:**
- End-to-end workflow completes without errors
- Response time < 3 seconds (upload to result display)
- 90% of test users can complete food scan independently
- Calibration reduces portion estimation error by ≥ 20%

### Business/Impact Evaluation

**Metrics:**
- Time saved vs. manual logging
- User satisfaction (qualitative feedback)
- Demonstration success (presentation and demo)

**Methodology:**
- Compare scan workflow time vs. manual entry time
- Collect feedback from demo users
- Document improvements and limitations

**Success Criteria:**
- Scanning is demonstrably faster than manual entry
- Clear value proposition articulated
- Limitations acknowledged and documented

---

## 13. Related Work

### Existing Solutions

1. **MyFitnessPal Meal Scan** — Food recognition in popular app, limited accuracy
2. **Calorie Mama** — Food recognition app, proprietary model
3. **Snap It, Nutritionix** — Restaurant food recognition API
4. **Bitesnap** — Food diary using image recognition

### Academic Research

1. **Food-101 paper** (Bossard et al., 2014) — Established benchmark dataset
2. **Deep Learning for Food Recognition** — Various papers on CNN architectures for food
3. **Nutrition5k Dataset** (Thames et al., 2021) — Dataset with portion size labels
4. **Portion size estimation from images** — Research on monocular depth estimation

### Key Insights

- Food recognition is a well-studied problem with ~80-90% accuracy achievable
- Portion estimation from 2D images is challenging; calibration methods help
- Pretrained models (ImageNet) provide strong baselines
- Real-world images have high variability (lighting, angles, presentation)

---

## 14. Detailed Feature Specification

### Core Feature: Food Image Upload & Recognition

**User Flow:**
1. User lands on homepage
2. Clicks "Scan Food" button
3. Uploads image (file picker or drag-drop)
4. System displays loading indicator
5. Results shown: food name, confidence, nutritional info

**Technical Implementation:**
- Frontend: File input with preview
- Backend: Receives image, runs inference, returns JSON
- Model: Preprocesses image, classifies, returns predictions

---

### Core Feature: Calibration Panel

**Purpose:** Improve portion size estimation accuracy using reference objects

**User Flow:**
1. After food is detected, user opens "Calibrate Portion" panel
2. User selects reference object type (coin, card, hand, plate diameter)
3. User provides reference dimension (e.g., "coin diameter: 24mm")
4. System calculates scale and adjusts portion estimate
5. Updated nutritional values displayed

**Technical Implementation:**
- **Input:** Reference object type and known dimension
- **Processing:** 
  - Detect reference object in image (or user marks it)
  - Calculate pixel-to-real-world ratio
  - Estimate food area/volume using scale
  - Adjust portion from "per 100g" to estimated serving size
- **Output:** Calibrated nutritional values for estimated portion

**Calibration Options:**
- **Coin:** User places coin next to food, enters coin diameter (20-25mm)
- **Credit card:** Standard size (85.60 × 53.98 mm)
- **Hand:** User enters hand width (approximate, 7-10cm)
- **Plate:** User enters plate diameter (20-30cm)
- **Manual override:** User directly enters estimated weight (grams)

**Advanced (Optional):**
- Save user's default calibration settings
- Learn from user corrections over time
- Automatic reference object detection (if model trained for it)

---

### Supporting Feature: Meal History

**User Flow:**
1. User clicks "History" in navigation
2. Views list of logged meals (date, time, food, calories)
3. Can click on meal to see details
4. Can delete meals

**Technical Implementation:**
- Database: Store meals with timestamp, food_name, nutrition_data, user_id
- Backend: CRUD endpoints for meal log
- Frontend: Display table/list with filtering options

---

## 15. Technology Stack (Proposed)

### Machine Learning
- **Framework:** PyTorch (preferred) or TensorFlow
- **Model:** Fine-tuned ResNet50, EfficientNet-B0, or MobileNetV3
- **Training:** Google Colab or local GPU
- **Dataset:** Food-101 (101,000 images, 101 classes) + augmentation

### Backend
- **Framework:** FastAPI (Python) — fast, modern, easy ML integration
- **Model Serving:** Load model at startup, inference endpoint
- **Database:** PostgreSQL (structured data) or SQLite (simpler option)
- **Image Processing:** Pillow, OpenCV
- **API Documentation:** Auto-generated by FastAPI (Swagger UI)

### Frontend
- **Framework:** React (modern, component-based) or plain HTML/CSS/JS (simpler)
- **HTTP Client:** Axios or Fetch API
- **UI Library:** Tailwind CSS or Bootstrap (responsive design)
- **State Management:** React Hooks (if using React)

### Deployment
- **Backend Hosting:** Render, Railway, Heroku free tier
- **Frontend Hosting:** Vercel, Netlify, or same server as backend
- **Database:** PostgreSQL on hosting platform or separate service

### Development Tools
- **Version Control:** Git + GitHub/GitLab
- **Environment:** Python venv, Node.js (if using React)
- **Testing:** pytest (backend), Jest (frontend if React)
- **Linting:** pylint/black (Python), ESLint (JavaScript)

---

## 16. Success Metrics Summary

| Dimension | Metric | Target |
|-----------|--------|--------|
| **Model** | Test accuracy | ≥ 85% |
| **Model** | Top-3 accuracy | ≥ 95% |
| **Model** | Inference time | < 2s |
| **System** | End-to-end response | < 3s |
| **UX** | Scan completion time | < 30s |
| **UX** | Calibration time | < 1 min |
| **Impact** | Time saved vs manual | > 80% reduction |
| **Quality** | Test pass rate | 100% (unit, integration) |

---

## 17. Project Phases Roadmap

### Phase 1: Setup & Dataset (Week 1-2)
- ✅ Repository structure created
- ⏳ Download and explore Food-101 dataset
- ⏳ Data preprocessing pipeline
- ⏳ Baseline model training

### Phase 2: Model Development (Week 3-5)
- Train fine-tuned models (ResNet, EfficientNet)
- Hyperparameter tuning
- Model evaluation and selection
- Save best model

### Phase 3: Backend Development (Week 4-6)
- FastAPI setup
- Image upload endpoint
- Model inference integration
- Nutritional database integration
- Meal logging endpoints

### Phase 4: Frontend Development (Week 5-7)
- UI design and wireframes
- Upload interface
- Results display
- Calibration panel
- Meal history view

### Phase 5: Calibration System (Week 6-8)
- Reference object calibration logic
- Portion size estimation algorithm
- UI for calibration
- Testing and validation

### Phase 6: Testing (Week 7-9)
- Unit tests
- Integration tests
- System tests
- User acceptance tests
- Bug fixes

### Phase 7: Documentation & Presentation (Week 9-10)
- Complete project portfolio
- PKM-KC proposal
- Presentation slides
- Demo preparation
- Final submission

---

## 18. Glossary

| Term | Definition |
|------|------------|
| **Calibration** | Process of using reference objects to improve portion size estimation |
| **Confidence score** | Model's certainty in prediction (0-100%) |
| **Food-101** | Public dataset of 101 food categories with 1000 images each |
| **Inference** | Process of using trained model to make predictions on new images |
| **Macros** | Macronutrients: protein, carbohydrates, fats |
| **Portion size** | Amount of food (in grams or volume) |
| **Top-k accuracy** | Model is correct if true label is in top k predictions |
| **Transfer learning** | Using pretrained model and fine-tuning for specific task |

---

## 19. Open Questions

1. **Dataset composition:** Which 20-30 food classes should we focus on initially?
2. **Calibration UX:** Should calibration be mandatory or optional?
3. **Multi-food handling:** Should Phase 1 reject multi-food images or attempt to handle them?
4. **User accounts:** Do we need user authentication or allow anonymous usage?
5. **Nutritional source:** Which API/database provides best free nutritional data?

**Action:** Discuss with team and decide within 1 week.

---

## 20. Approval

**Team Discussion:**  
Date: TBD  
Decision: NutriScan selected as project  

**Lecturer Approval:**  
Date: TBD (pending consultation)  
Comments: TBD  
Status: ⏳ Awaiting approval

---

## Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-12-14 | AI Agent + Team | Initial problem formulation based on NutriScan concept with calibration feature |

---

**Next Steps:**
1. Team review and refinement of this document
2. Decide on initial food categories (20-30 classes)
3. Prepare 1-page summary for lecturer
4. Schedule consultation
5. Upon approval, proceed to Phase 2: Dataset Validation
