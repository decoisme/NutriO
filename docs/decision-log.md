# Decision Log

## Purpose

Document all major project decisions with rationale, alternatives considered, and consequences.

## Template

Each decision should include:
- Date
- Decision
- Context/problem
- Alternatives considered
- Rationale for choice
- Consequences and trade-offs
- Decision maker(s)
- Status

---

## Decisions

### DEC-001: Repository Structure
**Date:** 2026-12-14  
**Decision:** Adopt the structured directory layout from AGENTS.md  
**Rationale:** Provides clear separation of concerns (ML code, application code, docs, tests) and follows industry best practices for ML projects  
**Alternatives:** Flat structure, monorepo with packages, separate repos for ML and app  
**Consequences:** Some initial setup overhead, but better long-term maintainability  
**Status:** ✅ Implemented

---

### DEC-002: Project Idea Selection
**Date:** 2026-12-14  
**Decision:** ✅ **NutriScan** — AI-Powered Nutritional Scanner  
**Context:** Selected from 5 evaluated candidates based on feasibility and user interest  
**Key Features:**
- Food image upload and recognition (20-30 categories)
- Nutritional information display (calories, protein, carbs, fat)
- **Calibration panel** for portion size estimation using reference objects
- Meal history tracking

**Rationale:**
- Strong feasibility score (30/35)
- Clear computer vision problem suited for Deep Learning
- Good dataset availability (Food-101)
- Real user pain point with market validation
- Feasible within timeline and team capability
- **User specifically requested calibration feature** for improved accuracy

**Alternatives Considered:**
- EcoSort (also 30/35, but less alignment with user interest)
- SentimentPulse (28/35, requires NLP expertise)
- TrafficVision (28/35, requires traffic data access)

**Consequences:**
- Need to acquire Food-101 or similar dataset immediately
- Requires CV expertise (fine-tuning CNNs)
- Need nutritional API integration
- Calibration system adds complexity but improves value
- Web development required for frontend

**Status:** ✅ Selected (awaiting lecturer approval)

---

### DEC-003: SDLC Model
**Date:** 2026-12-14  
**Decision:** ✅ **Agile/Scrum** with 2-week sprints  
**Context:** Must select one SDLC model and apply consistently throughout project  

**Rationale:**
- Best fit for ML projects with experimentation
- Allows iterative model improvement based on results
- Flexible to adjust features based on testing
- Supports parallel development (UI + ML model)
- Regular sprint reviews align with academic milestones

**Implementation:**
- Sprint duration: 2 weeks
- Sprint planning: Monday start of sprint
- Daily standups: Async updates in team chat
- Sprint review: End of sprint
- Retrospective: After each sprint

**Status:** ✅ Decided

---

### DEC-004: Frontend Technology Stack
**Date:** 2026-12-14  
**Decision:** ✅ **React + TypeScript + Supabase + Tailwind CSS**  

**Context:** Need to select frontend framework and database for meal logging

**Components:**
- **Framework:** React 18 with TypeScript
- **Database:** Supabase (PostgreSQL)
- **Styling:** Tailwind CSS
- **HTTP Client:** Axios
- **Build Tool:** Create React App

**Rationale:**
- React: Popular, component-based, good developer experience
- TypeScript: Type safety prevents bugs, better IDE support
- Supabase: Free tier, easy setup, real-time capabilities, PostgreSQL
- Tailwind: Rapid styling, responsive design, utility-first
- CRA: Quick setup, battle-tested, good for academic projects

**Alternatives Considered:**
- Vue + JavaScript (simpler but less job-market relevant)
- Next.js (overkill for this project scope)
- Firebase (Supabase preferred for PostgreSQL and open-source)
- Pure HTML/CSS/JS (too basic, no modern features)

**Status:** ✅ Implemented

---

### DEC-005: Backend Technology Stack
**Date:** 2026-12-14  
**Decision:** ⏳ **FastAPI + PyTorch** (pending ML team member confirmation)

**Context:** Need backend for ML model serving and API endpoints

**Proposed Stack:**
- **Framework:** FastAPI (Python)
- **ML Framework:** PyTorch
- **Model:** ResNet50 or EfficientNet (fine-tuned)
- **Dataset:** Food-101
- **Image Processing:** Pillow, OpenCV

**Rationale:**
- FastAPI: Modern, fast, automatic API docs, easy ML integration
- PyTorch: Flexible, research-friendly, good pretrained models
- Python: Same language for ML and backend

**Status:** ⏳ Pending ML team member confirmation

---

### DEC-006: Development Approach
**Date:** 2026-12-14  
**Decision:** ✅ **Parallel Development** (UI + ML model simultaneously)

**Context:** Team has members with different skills

**Approach:**
- **Frontend developer:** Build UI with mock data first
- **ML engineer:** Train model and develop inference separately
- **Integration:** Connect when both are ready

**Benefits:**
- ✅ No blocking dependencies
- ✅ Faster overall development
- ✅ Each member can focus on their strength
- ✅ Mock data allows UI testing without backend

**Mock Data Strategy:**
- Frontend uses `REACT_APP_USE_MOCK_DATA=true`
- Simulates API responses with realistic data
- Switch to real backend when ready (`USE_MOCK_DATA=false`)

**Status:** ✅ Implemented

---

### Template for Future Decisions

**Date:**  
**Decision:**  
**Context:**  
**Alternatives:**  
**Rationale:**  
**Consequences:**  
**Owner:**  
**Status:**

---

## Status Key

- ⏳ Pending
- 🔄 In Progress
- ✅ Implemented
- ❌ Rejected
- 🔁 Revisit Later
