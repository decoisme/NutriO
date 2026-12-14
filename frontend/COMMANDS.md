# Quick Command Reference

## Setup Commands (First Time Only)

```powershell
# 1. Install dependencies
cd frontend
npm install

# 2. Run app
npm start
```

That's it! `.env` file is already configured. ✅

---

## Daily Development Commands

```powershell
# Start development server
npm start

# Stop server
# Press Ctrl+C

# Build for production
npm run build

# Run tests
npm test
```

---

## Troubleshooting Commands

```powershell
# Clean install (if modules broken)
rm -rf node_modules package-lock.json
npm install

# Kill port 3000 if stuck
netstat -ano | findstr :3000
taskkill /PID <number> /F

# Check Node and npm versions
node --version
npm --version
```

---

## Git Commands

```powershell
# Check status
git status

# Create feature branch
git checkout -b feature/your-feature-name

# Add changes
git add .

# Commit
git commit -m "feat: your message"

# Push
git push origin feature/your-feature-name
```

---

## Supabase Quick Links

- **Dashboard:** https://supabase.com/dashboard/project/vchqmszhyzaqcehaaoqx
- **Table Editor:** https://supabase.com/dashboard/project/vchqmszhyzaqcehaaoqx/editor
- **SQL Editor:** https://supabase.com/dashboard/project/vchqmszhyzaqcehaaoqx/sql

---

## Project URLs

- **Local Dev:** http://localhost:3000
- **Backend API:** http://localhost:8000 (when ready)

---

## Quick Checks

```powershell
# Is app running?
# Open http://localhost:3000 in browser

# Check if Supabase connected?
# Save a meal and check Table Editor

# Check environment variables?
cat .env
```

---

**Most Used:** `npm start` and `Ctrl+C`  
That's really all you need! 🚀
