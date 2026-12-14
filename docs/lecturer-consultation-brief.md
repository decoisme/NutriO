# NutriScan — Lecturer Consultation Brief

**Prepared for:** Lecturer Approval Consultation  
**Date:** TBD  
**Team:** TBD  
**Course:** COSC6051001 — Deep Learning

---

## 1. Project Title

**NutriScan — AI-Powered Nutritional Scanner with Calibration System**

---

## 2. Problem Statement

**Current Situation:**  
Tracking nutritional intake is essential for health management, but manual food logging is time-consuming (5-10 minutes per meal) and error-prone. Users frequently misestimate portion sizes by 20-50%, leading to inaccurate tracking and low adherence (70% abandon within one month).

**Proposed Solution:**  
An AI-powered web application that uses Deep Learning-based computer vision to automatically identify food items from photos and provide detailed nutritional information. A calibration panel allows users to improve portion size estimation using reference objects.

**Value Proposition:**  
- Reduce food logging time from 5 minutes to under 30 seconds
- Improve portion estimation accuracy through calibration
- Remove barriers to consistent dietary tracking

---

## 3. Target Users

- **Primary:** Health-conscious individuals tracking diet for fitness or weight management
- **Secondary:** People with medical conditions requiring dietary monitoring (diabetes, kidney disease)

**User Need:** Fast, accurate way to understand what they're eating without manual database searches

---

## 4. Deep Learning Component

### Task Type
Multi-class image classification (Food Recognition)

### Model Approach
- **Architecture:** Fine-tuned pretrained CNN (ResNet50 or EfficientNet)
- **Input:** RGB food image (224x224 pixels)
- **Output:** Food category + confidence score + nutritional data
- **Training Method:** Transfer learning from ImageNet → fine-tuning on food dataset

### Why Deep Learning?
- Computer vision problem requiring feature extraction from complex, variable images
- Pretrained CNNs excel at image classification
- Traditional approaches (rule-based, hand-crafted features) insufficient for food variability
- Established research validates feasibility (Food-101 benchmark: ~85% accuracy achievable)

---

## 5. Dataset

### Primary Dataset: Food-101
- **Source:** https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/
- **Size:** 101,000 images across 101 food categories (1,000 images per class)
- **License:** Research and academic use allowed
- **Quality:** Real-world images with varied angles, lighting, and plating
- **Split:** Pre-defined 75,750 training / 25,250 test

### Dataset Validation Status
✅ Publicly available and accessible  
✅ License permits academic use  
✅ Sufficient size for transfer learning  
✅ Established benchmark with published baselines

### Scope Adjustment
- **Phase 1:** Focus on 20-30 most common/relevant food categories
- **Rationale:** Manageable scope for academic project, proves concept, allows quality over quantity

---

## 6. Technical Approach

### Architecture Overview
```
User → Frontend (React/HTML) 
     → Backend API (FastAPI) 
     → ML Model (PyTorch) 
     → Database (PostgreSQL)
```

### Key Components
1. **Image Upload Interface:** Mobile-responsive web UI
2. **Food Recognition Model:** Fine-tuned CNN for classification
3. **Nutritional Database:** Integration with USDA FoodData Central API
4. **Calibration System:** Reference object-based portion estimation
5. **Meal Logging:** Track history over time

### Innovation: Calibration Panel
Users can place reference objects (coin, credit card, etc.) next to food to improve portion size accuracy. System calculates pixel-to-real-world scale and adjusts nutritional estimates accordingly.

---

## 7. Expected Outcomes

### Model Performance
- **Top-1 Accuracy:** ≥ 85% on test set
- **Top-3 Accuracy:** ≥ 95% on test set
- **Inference Time:** < 2 seconds per image

### Application
- **End-to-end functional web app** (not just a model)
- Upload image → Get results in < 3 seconds
- Calibration improves portion accuracy by ≥ 20%

### Deliverables
- Trained Deep Learning model with evaluation report
- Functional web application with testing documentation
- Project Portfolio and PKM-KC Proposal
- Presentation with live demo

---

## 8. SDLC Model

**Recommended:** Agile (iterative development with 2-week sprints)

**Rationale:**
- Allows iterative model improvement based on validation results
- Flexible to adjust features based on testing feedback
- Facilitates continuous integration between ML and application development
- Regular sprint reviews align with academic milestone checking

**Alternative:** Incremental (if Agile coordination is challenging)

---

## 9. Feasibility Assessment

### Strengths ✅
- **Dataset:** Publicly available, well-established benchmark
- **Technical:** Standard computer vision pipeline, documented approaches
- **Evaluation:** Clear metrics, objective success criteria
- **End-to-end:** Straightforward application architecture
- **Impact:** Real user problem, market validation exists

### Challenges ⚠️
- **Portion estimation:** 2D images lack depth; calibration system mitigates this
- **Food variability:** Lighting, angles, presentation vary; data augmentation helps
- **Local foods:** Dataset may lack Indonesian dishes; focus on international foods initially
- **Integration:** Connecting model to app requires coordination; vertical slice approach reduces risk

### Risk Mitigation
- Start with baseline model early to validate feasibility
- Implement vertical slice (one food class end-to-end) before scaling
- Make calibration optional to avoid blocking core functionality
- Use established tools and frameworks to reduce complexity

---

## 10. Timeline (Proposed)

| Phase | Duration | Deliverables |
|-------|----------|--------------|
| **Setup & Dataset** | Week 1-2 | Dataset acquired, preprocessing pipeline, baseline model |
| **Model Development** | Week 3-5 | Trained model, evaluation report, model selection |
| **Backend Development** | Week 4-6 | API endpoints, model integration, nutrition service |
| **Frontend Development** | Week 5-7 | UI implementation, results display, calibration panel |
| **Testing** | Week 7-9 | Unit, integration, system, acceptance tests |
| **Documentation** | Week 9-10 | Portfolio, proposal, presentation, final polish |

**Total:** 10 weeks (adjustable based on actual deadline)

---

## 11. Assessment Criteria Alignment

### 1. Business Opportunity & Problem (10%)
✅ Clear health/fitness market need  
✅ Evidence from existing apps (MyFitnessPal 200M users)  
✅ Measurable pain points (time, accuracy, adherence)

### 2. Problem Formulation & SDLC (30%)
✅ Detailed problem statement with evidence  
✅ Clear objectives, scope, and constraints  
✅ Agile SDLC with defined phases and tools  
✅ Requirements documented (functional & non-functional)

### 3. Solution Design (20%)
✅ Appropriate AI architecture (CNN for image classification)  
✅ Dataset validated and accessible  
✅ System architecture designed (frontend, backend, ML, DB)  
✅ Calibration innovation addresses key challenge

### 4. Implementation (20%)
✅ Functional application (not just model)  
✅ Proper coding practices (Git, testing, documentation)  
✅ End-to-end integration planned

### 5. Evaluation & Analysis (10%)
✅ Clear metrics (accuracy, precision, recall, F1)  
✅ Baseline comparison  
✅ Error analysis planned  
✅ Application testing methodology defined

---

## 12. Questions for Discussion

1. **Scope:** Is 20-30 food categories sufficient for Phase 1, or should we aim for more?
2. **Calibration:** Is the reference object calibration approach acceptable, or would you recommend a different method?
3. **Dataset:** Any concerns about using Food-101, or recommendations for alternatives?
4. **Multi-food:** Should we attempt multi-food detection in Phase 1, or is single-food focus appropriate?
5. **Local context:** Should we prioritize Indonesian foods, or is international food focus acceptable?
6. **User accounts:** Is anonymous usage sufficient, or should we implement authentication?

---

## 13. Team Readiness

**Skills Available:** (Fill in after team discussion)
- Python programming: [Level]
- Machine Learning basics: [Level]
- Web development: [Level]
- Git/version control: [Level]

**Resources:**
- GPU access: [Colab / Local / University]
- Time commitment: [Hours per week per member]

**Team Size:** 3-5 members (TBD)

---

## 14. Expected Support Needed

- Approval to proceed with this project idea
- Guidance on scope (is 20-30 categories appropriate?)
- Recommendation on SDLC choice (Agile vs alternatives)
- Clarification on dataset usage requirements (licenses, documentation)
- Feedback on calibration approach

---

## 15. References

1. Bossard, L., Guillaumin, M., & Van Gool, L. (2014). Food-101 – Mining Discriminative Components with Random Forests. ECCV 2014.
2. USDA FoodData Central: https://fdc.nal.usda.gov/
3. Thames, Q., et al. (2021). Nutrition5k: Towards Automatic Nutritional Understanding of Generic Food. CVPR 2021.

---

## 16. Next Steps Upon Approval

1. Finalize team roles and responsibility matrix
2. Set up project management board (Trello/Jira)
3. Download and validate Food-101 dataset
4. Begin Phase 2: Problem Validation & Feasibility
5. Create detailed sprint plan with milestones
6. Set up development environment and Git repository

---

**Prepared by:** [Team Lead Name]  
**Contact:** [Email]  
**Date Prepared:** 2026-12-14  
**Consultation Date:** TBD

---

## Appendix: Supporting Documents

- Full problem formulation: `docs/problem-formulation.md`
- System architecture: `docs/architecture/system-overview.md`
- Risk register: `docs/risk-register.md`
- Project ideas comparison: `docs/project-ideas.md`
