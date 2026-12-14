# Quick Start Guide — Deep Learning Project

## For Team Members Joining the Repository

### 1. Prerequisites

- Git installed and configured
- GitHub/GitLab account with repository access
- Python 3.8+ (recommended: 3.10 or 3.11)
- Text editor or IDE (VS Code, PyCharm, etc.)
- (Optional) GPU access for model training

### 2. Initial Setup

```powershell
# Clone the repository
git clone <repository-url>
cd <project-folder>

# Check current structure
Get-ChildItem

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies (once requirements.txt is created)
# pip install -r requirements.txt
```

### 3. Important Files to Read First

1. **AGENTS.md** — Complete project instructions and guidelines
2. **README.md** — Project overview
3. **docs/project-ideas.md** — Evaluated project candidates
4. **docs/decision-log.md** — Decisions made so far
5. **docs/risk-register.md** — Project risks

### 4. Git Workflow

```powershell
# Always start from latest main
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/your-feature-name

# Make changes, then stage and commit
git add <files>
git commit -m "feat: descriptive commit message"

# Push to remote
git push -u origin feature/your-feature-name

# Create Pull Request on GitHub/GitLab
# Wait for review and approval
# Merge after approval
```

### 5. Commit Message Convention

Format: `<type>: <description>`

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Adding or updating tests
- `refactor`: Code refactoring
- `style`: Code style changes (formatting)
- `chore`: Maintenance tasks

**Examples:**
```
feat: add image preprocessing pipeline
fix: handle invalid file uploads
docs: update model training instructions
test: add unit tests for data loader
```

### 6. Project Status Check

**Current Status:** Project initialization  
**Phase:** Phase 1 — Discovery and Opportunity Identification  
**Next Milestone:** Select project idea and get lecturer approval

**Key Decisions Pending:**
- [ ] Project idea selection
- [ ] SDLC model choice
- [ ] Team role assignments
- [ ] Technology stack finalization

### 7. Getting Help

**For Project Questions:**
- Check AGENTS.md first
- Review docs/ folder
- Ask in team communication channel
- Raise in team meetings

**For Technical Issues:**
- Check existing issues in repository
- Consult with team technical leads
- Document solutions for future reference

### 8. Weekly Team Workflow (Once Established)

**Monday:**
- Sprint planning / task assignment
- Review last week's progress

**Mid-Week:**
- Daily standups (async or sync)
- Code reviews
- Pair programming sessions

**Friday:**
- Sprint review
- Update documentation
- Plan next week

### 9. Contribution Tracking

Your contributions will be tracked through:
- Git commits
- Pull requests
- Task completion on project board
- Documentation updates
- Code reviews
- Meeting participation

**Important:** All contributions must be traceable and demonstrable. Ensure your work is visible in the repository.

### 10. AI Tool Usage

If you use AI coding assistants (Copilot, ChatGPT, Claude, etc.):

1. **Review and understand** all AI-generated code
2. **Test** the code before committing
3. **Document** usage in `docs/ai-usage-log.md`
4. **Be prepared** to explain the code

**Never:**
- Copy-paste AI code without understanding
- Submit untested AI-generated code
- Use AI to avoid learning or contributing

### 11. Quality Standards

Before submitting any work:

- [ ] Code runs without errors
- [ ] Code follows project conventions
- [ ] Tests pass (if applicable)
- [ ] Documentation updated
- [ ] AI usage logged (if used)
- [ ] Ready to explain your work

### 12. Emergency Contacts

**Team Lead:**  
**Technical Lead:**  
**Lecturer:**

---

## Troubleshooting

### Virtual Environment Issues

**Problem:** Cannot activate venv  
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Git Issues

**Problem:** Merge conflicts  
**Solution:**
1. Communicate with team
2. Pull latest changes
3. Resolve conflicts locally
4. Test thoroughly
5. Commit and push

**Problem:** Accidentally committed to main  
**Solution:**
1. Don't panic
2. Alert team immediately
3. Follow team's revert procedure

### Python Issues

**Problem:** Import errors  
**Solution:**
1. Verify virtual environment is activated
2. Check requirements.txt is installed
3. Verify Python version

---

## Next Steps After Setup

1. **Join team meeting** to understand current status
2. **Review project-ideas.md** to prepare for selection discussion
3. **Check project board** for available tasks
4. **Introduce yourself** in team communication channel
5. **Ask questions** — better to clarify than assume

Welcome to the team! 🚀
