# Team Discussion Guide — Project Selection

## Purpose

This guide helps structure your first team meeting to select the project idea and make initial technical decisions.

---

## Meeting Agenda (Suggested 90-120 minutes)

### 1. Introduction (10 min)
- Review assessment requirements from AGENTS.md
- Understand deliverables and timeline
- Clarify roles needed

### 2. Project Ideas Review (40 min)
- Each member reads `docs/project-ideas.md` individually (15 min)
- Discussion: First impressions and questions (25 min)

### 3. Team Capability Assessment (20 min)

**Skills Inventory:**
- Who has experience with:
  - Python and ML libraries (PyTorch, TensorFlow, scikit-learn)?
  - Computer vision (CV) or Natural Language Processing (NLP)?
  - Web development (frontend: React/Vue, backend: Flask/FastAPI)?
  - Mobile development?
  - Database design and management?
  - Git and collaborative development?

**Resource Check:**
- GPU access (personal, university, cloud credits)?
- Time availability per week per member?
- Data collection capability (if needed)?

### 4. Project Ranking (20 min)

**Individual Ranking:**
Each member ranks the 5 candidates (1 = most preferred, 5 = least preferred):

| Member Name | Rank 1 | Rank 2 | Rank 3 | Rank 4 | Rank 5 |
|-------------|--------|--------|--------|--------|--------|
| Member 1    |        |        |        |        |        |
| Member 2    |        |        |        |        |        |
| Member 3    |        |        |        |        |        |
| Member 4    |        |        |        |        |        |
| Member 5    |        |        |        |        |        |

**Scoring:** 5 points for Rank 1, 4 for Rank 2, etc. Sum scores to find team preference.

### 5. Feasibility Deep Dive (20 min)

For the top 2 ranked projects, discuss:

**Dataset Validation:**
- Can we access the dataset right now?
- What's the license?
- Is the size manageable?
- Does it need preprocessing?

**Technical Validation:**
- Do we have the skills?
- Can we train the model with our resources?
- Can we build the application?
- Are there major unknowns?

**Timeline Validation:**
- Can we complete all phases before the deadline?
- What's the critical path?
- What could go wrong?

### 6. Decision & Next Steps (10 min)

**Select:**
- Primary choice
- Backup choice (in case lecturer requests changes)

**Action Items:**
| Action | Owner | Deadline |
|--------|-------|----------|
| Download and inspect dataset for primary choice | | |
| Create feasibility study document | | |
| Schedule lecturer consultation | | |
| Set up project management board | | |
| Initialize Git repository with branch protection | | |
| Define team roles and responsibilities | | |

---

## Decision Framework

### Must-Have Criteria (All must be YES)
- [ ] Can we legally access the required dataset?
- [ ] Can we train a model with available compute resources?
- [ ] Can we build a functional application (not just a model)?
- [ ] Can we complete the project before the deadline?
- [ ] Does everyone understand their potential contribution?

### Nice-to-Have Criteria (The more YES, the better)
- [ ] Team is genuinely interested in the problem domain
- [ ] Dataset is immediately available (no collection needed)
- [ ] We have prior experience with the required ML task
- [ ] Clear commercial or social impact
- [ ] Application type matches team frontend/backend skills
- [ ] Project is likely to impress in presentation

### Red Flags (These should trigger serious discussion)
- ⚠️ No one has experience with the ML task type
- ⚠️ Dataset requires collection or annotation
- ⚠️ Safety-critical application (medical, financial, security)
- ⚠️ Requires external API access we don't have
- ⚠️ Deployment requires resources we can't access
- ⚠️ Evaluation metrics are subjective or unclear

---

## Team Roles to Consider

**Note:** Roles can overlap. In a 3-5 person team, one person may wear multiple hats.

| Role | Responsibilities | Skills Needed |
|------|------------------|---------------|
| **ML Engineer** | Model training, evaluation, hyperparameter tuning | PyTorch/TF, ML fundamentals |
| **Data Engineer** | Data preprocessing, pipeline, augmentation | Python, pandas, data cleaning |
| **Backend Developer** | API, model serving, database | Flask/FastAPI, REST APIs |
| **Frontend Developer** | UI/UX, user interaction | React/Vue, HTML/CSS/JS |
| **Project Manager** | Timeline, task tracking, coordination | Organization, communication |
| **Documentation Lead** | Portfolio, testing docs, README | Writing, attention to detail |
| **DevOps/Deployment** | Environment setup, deployment | Docker, cloud platforms (optional) |

**Recommendation:** Assign roles based on strengths, but everyone should contribute to multiple areas for learning and to demonstrate individual contribution.

---

## Questions to Answer by End of Meeting

1. **Which project idea do we choose?**
   - Primary:
   - Backup:

2. **What SDLC model will we use?**
   - Choice:
   - Rationale:

3. **Who takes which primary role?**
   - ML Engineer:
   - Data Engineer:
   - Backend Developer:
   - Frontend Developer:
   - Project Manager:
   - Documentation Lead:

4. **What's our Git workflow?**
   - Branching strategy:
   - PR review process:
   - Commit conventions:

5. **What project management tool will we use?**
   - Tool:
   - Who sets it up:

6. **When will we meet weekly?**
   - Day/time:
   - Duration:
   - Format (in-person/online):

7. **When will we consult with the lecturer?**
   - Target date:
   - Who prepares materials:

8. **What's our communication channel?**
   - Primary (e.g., WhatsApp, Discord, Slack):
   - For code discussions:
   - For documentation sharing:

---

## After the Meeting

**Team Lead** should:
1. Update `docs/decision-log.md` with the project choice
2. Create the first entry in `docs/meeting-notes/`
3. Set up the project management board
4. Schedule lecturer consultation
5. Send meeting summary to all members

**All Members** should:
1. Accept calendar invite for weekly meetings
2. Join communication channels
3. Clone repository and verify they can run Git commands
4. Begin assigned action items

---

## Meeting Notes Template

Create a new file `docs/meeting-notes/YYYY-MM-DD-meeting-01.md`:

```markdown
# Team Meeting 01 — Project Selection

**Date:** YYYY-MM-DD  
**Time:** HH:MM - HH:MM  
**Attendees:** [List all members]  
**Absent:** [If any]

## Agenda
- 

## Discussions
- 

## Decisions Made
- 

## Action Items
| Action | Owner | Deadline | Status |
|--------|-------|----------|--------|
|        |       |          |        |

## Next Meeting
**Date:**  
**Agenda:**  
```

---

## Tips for a Productive Meeting

✅ **Do:**
- Come prepared (read project-ideas.md beforehand)
- Listen to everyone's input
- Focus on feasibility over novelty
- Be honest about skills and availability
- Document everything

❌ **Don't:**
- Choose a project just because it sounds impressive
- Ignore red flags or hope they'll resolve themselves
- Commit to unrealistic timelines
- Leave without clear action items and owners

---

## Need Help?

If your team is stuck deciding between options, consider:

1. **Dataset First:** Pick the project where the dataset is immediately usable
2. **Skills First:** Pick the project that best matches your team's current skills
3. **Impact First:** Pick the project with the clearest value proposition
4. **Timeline First:** Pick the simplest project to maximize chances of completion

**Remember:** A well-executed simple project is better than an ambitious project that doesn't finish.
