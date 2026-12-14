# Deep Learning Project Ideas — Evaluation and Comparison

**Generated:** 2026-12-14  
**Status:** Awaiting team discussion and lecturer approval  
**Next Step:** Team review → Select 1-2 finalists → Lecturer consultation

---

## Evaluation Criteria

Each candidate is evaluated on:

1. **Problem Urgency** — Is this a real, validated problem worth solving?
2. **Dataset Feasibility** — Can we access quality data with proper licensing?
3. **DL Relevance** — Does Deep Learning provide meaningful advantage over simpler methods?
4. **Technical Feasibility** — Can we implement this within available time, skills, and resources?
5. **Business/Impact Potential** — Can we articulate clear value or opportunity?
6. **Evaluation Clarity** — Can we measure success objectively?
7. **End-to-End Viability** — Can we build a working application, not just a model?

**Scoring:** 1 (weak) to 5 (strong)

---

## Candidate 1: NutriScan — Food Recognition and Nutritional Analysis

### Problem Statement

Many people struggle to track their nutritional intake accurately. Manual food logging is tedious and error-prone. Users need a faster, more accurate way to understand what they're eating.

### Proposed Solution

A mobile-first web application that uses image recognition to identify food items from photos and provide detailed nutritional information (calories, macros, vitamins). Users can track meals over time and receive dietary insights.

### Target Users

- Health-conscious individuals tracking diet
- People with dietary restrictions or medical conditions (diabetes, allergies)
- Fitness enthusiasts monitoring macros
- General users curious about nutritional content

### Technical Approach

**Deep Learning Component:**
- **Task:** Multi-label image classification
- **Model Options:** Fine-tuned ResNet50, EfficientNet, or Vision Transformer on food dataset
- **Input:** Food image (single item or plated meal)
- **Output:** Food class predictions with confidence scores

**Dataset Options:**
- Food-101 (101,000 images, 101 classes) — MIT license, well-established
- UECFOOD-256 (256 categories, Asian foods) — freely available
- Open Food Facts — nutritional database with 2M+ products
- Considerations: May need to combine datasets or augment for local Indonesian foods

**Application Architecture:**
- **Frontend:** React/Vue web app (mobile-responsive)
- **Backend:** FastAPI or Flask (Python)
- **Model Serving:** TensorFlow Serving or PyTorch inference endpoint
- **Database:** PostgreSQL for user data and meal history
- **Nutritional API:** Integration with USDA FoodData Central or similar

**SDLC Recommendation:** Agile (iterative model improvement and feature development)

### Evaluation Metrics

- **Model:** Top-1 accuracy, Top-5 accuracy, per-class F1-score
- **Application:** Prediction latency, user task completion rate
- **Business:** User engagement, tracking consistency

### Risks and Challenges

- Food images highly variable (lighting, angles, portions)
- Portion size estimation challenging from single image
- Local/Indonesian foods may be underrepresented in datasets
- Nutritional data accuracy depends on external database
- User privacy if storing meal photos

### Feasibility Score

| Criterion | Score | Justification |
|-----------|-------|---------------|
| Problem Urgency | 4/5 | Real user pain point, validated by market (MyFitnessPal, Yazio) |
| Dataset Feasibility | 4/5 | Multiple public datasets available, though may need augmentation |
| DL Relevance | 5/5 | Computer vision problem perfectly suited for CNNs/transformers |
| Technical Feasibility | 4/5 | Standard classification pipeline, well-documented approaches |
| Business/Impact | 4/5 | Clear value proposition, potential for health impact |
| Evaluation Clarity | 5/5 | Standard classification metrics, easy to measure |
| End-to-End Viability | 4/5 | Full stack required but straightforward integration |
| **Total** | **30/35** | **Strong candidate** |

### Implementation Complexity

**Medium-High.** Requires image preprocessing, model training, API integration, and responsive UI. Main challenge is handling real-world image variability.

---

## Candidate 2: SentimentPulse — Indonesian Social Media Sentiment Analysis

### Problem Statement

Businesses and organizations need to understand public sentiment about their products, services, or policies from Indonesian social media. Manual monitoring is time-consuming and inconsistent. Existing sentiment tools often perform poorly on Indonesian language and local context.

### Proposed Solution

A dashboard application that analyzes Indonesian text from social media (Twitter, Instagram captions, reviews) to detect sentiment (positive, negative, neutral), emotion categories, and trending topics. Provides visualizations and reports.

### Target Users

- Marketing teams monitoring brand perception
- Customer service teams tracking complaints
- Product managers gathering feedback
- Political campaigns or NGOs measuring public opinion

### Technical Approach

**Deep Learning Component:**
- **Task:** Text classification (sentiment + emotion)
- **Model Options:** 
  - Fine-tune IndoBERT or IndoNLU (Indonesian language models)
  - BiLSTM with Indonesian word embeddings
  - Transformer-based multilingual models (mBERT, XLM-R)
- **Input:** Indonesian text (tweets, comments, reviews)
- **Output:** Sentiment class + confidence, optional emotion tags

**Dataset Options:**
- IndoNLU benchmark datasets (SmSA, EmotionID)
- Indonesian Twitter sentiment datasets (GitHub, Kaggle)
- Prosa.ai dataset (if accessible)
- May need to collect and annotate additional data

**Application Architecture:**
- **Frontend:** React dashboard with charts (Chart.js, D3)
- **Backend:** FastAPI (Python) with background workers
- **Model:** BERT-based model, PyTorch
- **Database:** MongoDB for text storage, PostgreSQL for analytics
- **Data Collection:** Twitter API v2 (Academic access) or scraping

**SDLC Recommendation:** Agile with continuous model refinement

### Evaluation Metrics

- **Model:** Accuracy, Precision, Recall, F1-score per class, Confusion matrix
- **Application:** Processing throughput, dashboard responsiveness

### Risks and Challenges

- Indonesian language nuances, slang, and mixed language (code-switching)
- Sarcasm and context-dependent sentiment difficult to detect
- Social media API access restrictions
- Class imbalance in sentiment datasets
- Annotation quality if creating custom dataset

### Feasibility Score

| Criterion | Score | Justification |
|-----------|-------|---------------|
| Problem Urgency | 4/5 | Real business need, existing tools poor for Indonesian |
| Dataset Feasibility | 3/5 | Some datasets available but may need augmentation/collection |
| DL Relevance | 5/5 | NLP task where transformers excel |
| Technical Feasibility | 3/5 | Requires NLP expertise, language-specific challenges |
| Business/Impact | 4/5 | Clear commercial value for Indonesian market |
| Evaluation Clarity | 5/5 | Standard classification metrics |
| End-to-End Viability | 4/5 | Dashboard + API straightforward once model works |
| **Total** | **28/35** | **Solid candidate** |

### Implementation Complexity

**High.** NLP requires careful preprocessing, handling Indonesian morphology, dealing with noisy social media text, and potentially collecting/annotating data.

---

## Candidate 3: TrafficVision — Traffic Density Estimation from Images

### Problem Statement

Urban traffic congestion causes economic losses and reduced quality of life. Real-time traffic monitoring helps with route planning and traffic management. Current solutions rely on expensive sensor infrastructure or manual reporting.

### Proposed Solution

A system that analyzes traffic camera images or user-submitted photos to estimate traffic density levels (clear, moderate, congested, jammed). Can be integrated into navigation apps or traffic management dashboards.

### Target Users

- City traffic management authorities
- Navigation app providers
- Commuters planning routes
- Logistics companies optimizing delivery times

### Technical Approach

**Deep Learning Component:**
- **Task:** Image classification or regression (density estimation)
- **Model Options:** 
  - CNN for classification (4-5 density levels)
  - Object detection (YOLO, Faster R-CNN) + vehicle counting
  - Crowd density estimation approaches adapted for vehicles
- **Input:** Road/highway camera images
- **Output:** Traffic density class or vehicle count

**Dataset Options:**
- GRAM Road-Traffic Monitoring (GTM) dataset
- Vehicle detection datasets (COCO vehicles, KITTI)
- May need to collect local traffic camera images
- Synthetic data generation possible

**Application Architecture:**
- **Frontend:** Web dashboard with map integration (Leaflet, Mapbox)
- **Backend:** FastAPI or Flask
- **Model:** PyTorch or TensorFlow
- **Storage:** S3 or MinIO for images
- **Real-time:** WebSocket for live updates (optional)

**SDLC Recommendation:** Iterative/Incremental (start with classification, expand to detection)

### Evaluation Metrics

- **Model:** Classification accuracy, MAE for vehicle count, IoU for detection
- **Application:** Inference latency per frame

### Risks and Challenges

- Dataset may not reflect local traffic patterns (Jakarta vs other cities)
- Weather and lighting conditions affect performance
- Real-time processing requirements may be computationally expensive
- Access to traffic camera feeds for testing
- Privacy concerns with public camera usage

### Feasibility Score

| Criterion | Score | Justification |
|-----------|-------|---------------|
| Problem Urgency | 5/5 | Critical urban problem with clear economic impact |
| Dataset Feasibility | 3/5 | Some datasets available but may not match local context |
| DL Relevance | 4/5 | Computer vision problem, though simpler methods may work for basic density |
| Technical Feasibility | 3/5 | Vehicle detection well-studied, but real-time processing challenging |
| Business/Impact | 5/5 | Strong government and commercial interest |
| Evaluation Clarity | 4/5 | Clear metrics but ground truth collection challenging |
| End-to-End Viability | 4/5 | Dashboard feasible, real-time integration complex |
| **Total** | **28/35** | **Solid candidate** |

### Implementation Complexity

**Medium-High.** Computer vision pipeline is standard, but achieving good performance across varied conditions and ensuring real-time processing adds complexity.

---

## Candidate 4: MediAssist — Medical Symptom Checker and Disease Prediction

### Problem Statement

Many people delay seeking medical help or misdiagnose their conditions. Especially in areas with limited healthcare access, an AI-assisted preliminary screening tool could help people understand when to seek care and what specialists to consult.

### Proposed Solution

A conversational application where users describe symptoms and receive potential condition predictions with confidence scores, recommended specialist types, and urgency assessment. Includes disclaimer that this is not medical diagnosis.

### Target Users

- General public seeking preliminary health information
- Community health workers in underserved areas
- Telemedicine platforms as triage tool

### Technical Approach

**Deep Learning Component:**
- **Task:** Multi-label classification (symptoms → possible conditions)
- **Model Options:**
  - BERT-based text classification on symptom descriptions
  - Multi-layer perceptron on structured symptom features
  - Retrieval-based system with neural ranking
- **Input:** Symptom descriptions (text or structured)
- **Output:** Ranked list of possible conditions with probabilities

**Dataset Options:**
- DDXPlus symptom-disease dataset
- Disease symptom datasets from Kaggle or research papers
- May need to validate for Indonesian medical context
- **Challenge:** Medical datasets are sensitive and require expert validation

**Application Architecture:**
- **Frontend:** React chat interface or form
- **Backend:** FastAPI
- **Model:** PyTorch or TensorFlow
- **Database:** PostgreSQL for user sessions
- **Disclaimer:** Prominent medical disclaimer on all outputs

**SDLC Recommendation:** Waterfall or V-Model (heavy emphasis on validation and safety)

### Evaluation Metrics

- **Model:** Top-k accuracy, Precision@k, Recall@k
- **Safety:** False negative rate for serious conditions (critical)
- **Application:** User satisfaction, trust indicators

### Risks and Challenges

⚠️ **HIGH RISK PROJECT:**
- **Medical accuracy critical:** Wrong prediction could delay proper care
- **Liability concerns:** Even with disclaimers, ethical responsibility is high
- **Dataset validation:** Requires medical expert review
- **Regulatory compliance:** May need approval for health-related applications
- **Cultural context:** Symptom descriptions vary across cultures and languages
- **Bias risks:** Model could perform poorly on underrepresented conditions

### Feasibility Score

| Criterion | Score | Justification |
|-----------|-------|---------------|
| Problem Urgency | 5/5 | Healthcare access is a critical issue |
| Dataset Feasibility | 2/5 | Medical datasets require expert validation, licensing unclear |
| DL Relevance | 3/5 | Classification task, but rule-based systems may be safer baseline |
| Technical Feasibility | 2/5 | Model is feasible but validation and safety requirements are heavy |
| Business/Impact | 5/5 | Huge potential impact but high regulatory barriers |
| Evaluation Clarity | 2/5 | Hard to evaluate without medical ground truth and clinical validation |
| End-to-End Viability | 3/5 | Application is straightforward but safety constraints limit functionality |
| **Total** | **22/35** | **High-risk candidate — not recommended without medical expertise** |

### Implementation Complexity

**Very High.** Requires medical domain knowledge, ethical review, careful validation, and potentially regulatory approval. Safety-critical application.

**Recommendation:** Only pursue if team has medical advisor and clear ethical approval process.

---

## Candidate 5: EcoSort — Waste Classification for Recycling

### Problem Statement

Poor waste sorting reduces recycling effectiveness and increases environmental impact. Many people are unsure how to properly classify waste (organic, plastic, paper, metal, glass, hazardous). An automated classifier could assist with proper sorting.

### Proposed Solution

A mobile-friendly application that uses image recognition to classify waste items into recycling categories. Provides disposal instructions and educational content about recycling.

### Target Users

- Households trying to recycle properly
- Schools and educational institutions
- Waste management facilities
- Environmental NGOs promoting recycling

### Technical Approach

**Deep Learning Component:**
- **Task:** Multi-class image classification
- **Model Options:**
  - Fine-tuned MobileNet or EfficientNet (optimized for mobile)
  - Custom CNN trained on waste images
- **Input:** Photo of waste item
- **Output:** Waste category + disposal instructions

**Dataset Options:**
- TrashNet (6 classes, 2,500+ images)
- Waste Classification Dataset (Kaggle, 25,000+ images)
- TACO (Trash Annotations in Context) — 1,500 images, 60 categories
- May need to collect local context data (Indonesian packaging)

**Application Architecture:**
- **Frontend:** Progressive Web App (PWA) with camera access
- **Backend:** Flask or FastAPI
- **Model:** TensorFlow Lite or PyTorch Mobile for on-device inference
- **Database:** PostgreSQL for user contributions and feedback
- **Educational Content:** Static content management

**SDLC Recommendation:** Agile (iterative improvements based on user testing)

### Evaluation Metrics

- **Model:** Accuracy, Precision, Recall, F1-score per category
- **Application:** Classification latency, user satisfaction
- **Impact:** User behavior change (requires longitudinal study)

### Risks and Challenges

- Dataset may not cover all local waste types
- Image quality variability (poor lighting, partial objects)
- Multiple objects in one image
- Regional differences in recycling rules
- Limited environmental impact if not widely adopted

### Feasibility Score

| Criterion | Score | Justification |
|-----------|-------|---------------|
| Problem Urgency | 4/5 | Environmental issue with growing awareness |
| Dataset Feasibility | 4/5 | Multiple public datasets available, augmentation possible |
| DL Relevance | 4/5 | Image classification problem suits CNNs well |
| Technical Feasibility | 5/5 | Straightforward classification, well-documented approaches |
| Business/Impact | 3/5 | Social impact strong, commercial model less clear |
| Evaluation Clarity | 5/5 | Standard classification metrics |
| End-to-End Viability | 5/5 | Simple app architecture, mobile-first approach feasible |
| **Total** | **30/35** | **Strong candidate** |

### Implementation Complexity

**Medium.** Standard image classification pipeline with straightforward application requirements. Main complexity is ensuring diverse training data and handling edge cases.

---

## Comparison Summary

| Candidate | Total Score | Strengths | Concerns | Recommended? |
|-----------|-------------|-----------|----------|--------------|
| **1. NutriScan** | 30/35 | Strong problem validation, clear DL application, good datasets, commercial potential | Need nutritional database integration, portion estimation challenging | ✅ **Yes** |
| **2. SentimentPulse** | 28/35 | Business value clear, transformers excel at NLP, local language advantage | Dataset may need augmentation, Indonesian NLP complex | ✅ **Yes** |
| **3. TrafficVision** | 28/35 | Critical urban problem, strong impact potential, clear evaluation | Real-time processing demanding, local dataset needed | ✅ **Yes** |
| **4. MediAssist** | 22/35 | Huge potential impact, interesting problem | ⚠️ Safety-critical, requires medical expertise, ethical risks high | ⚠️ **No** (unless medical advisor available) |
| **5. EcoSort** | 30/35 | Straightforward implementation, good datasets, positive social impact, mobile-friendly | Commercial model unclear, behavior change hard to measure | ✅ **Yes** |

---

## Recommendations for Team Discussion

### Top Tier (Recommended)

1. **NutriScan** — Best overall balance of feasibility, impact, and technical interest
2. **EcoSort** — Simplest implementation, clear success criteria, positive impact

### Second Tier (Also Viable)

3. **SentimentPulse** — Good if team interested in NLP and has Indonesian language capability
4. **TrafficVision** — Good if team interested in object detection and has access to traffic data

### Not Recommended

5. **MediAssist** — Only if medical domain expert can join as advisor and ethical approval secured

---

## Next Steps

1. **Team Discussion (1-2 days)**
   - Review all candidates
   - Consider team skills and interests
   - Discuss resource availability (GPU access, data collection capability)
   - Rank preferences

2. **Dataset Validation (3-5 days)**
   - For top 2 choices, actually download and inspect datasets
   - Verify licenses and terms
   - Check data quality and size
   - Confirm feasibility

3. **Lecturer Consultation**
   - Present top 1-2 candidates with justification
   - Get approval or feedback
   - Adjust based on guidance

4. **Final Decision & Phase 2**
   - Lock in project choice
   - Update project decisions register
   - Begin Problem Validation and Feasibility phase

---

## Questions to Guide Selection

**For the team to answer:**

1. What skills does our team have? (Web dev, mobile, NLP, computer vision, ML experience?)
2. What are we most interested in learning?
3. Do we have access to GPU resources for training?
4. How much time can we dedicate to data collection/annotation if needed?
5. Do we prefer B2C (direct users) or B2B (business clients) application?
6. Are we willing to integrate with external APIs?

**Critical validation questions:**

- Can we access and use the dataset legally?
- Can we train a model with available compute resources?
- Can we build the full application (not just model) in available time?
- Can we evaluate success objectively?
- Is the problem real and validated?

---

## Additional Ideas (If Top 5 Rejected)

If none of the above work, other possibilities include:

- **Plant Disease Detection** — Agricultural CV application
- **Fake News Detection** — NLP classification for Indonesian news
- **Handwriting Recognition** — OCR for forms/documents
- **Music Genre Classification** — Audio classification
- **Fraud Detection** — Financial transaction anomaly detection
- **Document Summarization** — NLP text summarization

These can be developed into full proposals if requested.
