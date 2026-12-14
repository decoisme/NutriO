# 🚀 Backend Deployment Guide (Render.com)

## Prerequisites
- ✅ GitHub account
- ✅ Render.com account (gratis, daftar dengan GitHub)
- ✅ USDA API Key (store only as the Render `USDA_API_KEY` environment variable)

---

## 📝 Step-by-Step Deployment

### **Step 1: Push Code ke GitHub** (5 menit)

```bash
# Di terminal, dari root project
cd C:\Users\WIN10\Downloads\NutriO

# Initialize git jika belum
git init

# Add all files
git add .

# Commit
git commit -m "Add backend for Render deployment"

# Create GitHub repo (via browser atau gh CLI)
# Di GitHub.com → New Repository → "nutrio" → Create

# Add remote dan push
git remote add origin https://github.com/YOUR_USERNAME/nutrio.git
git branch -M main
git push -u origin main
```

### **Step 2: Connect Render ke GitHub** (3 menit)

1. **Buka [render.com](https://render.com)**
2. **Sign Up / Login** dengan GitHub
3. **Authorize Render** untuk akses GitHub repos

### **Step 3: Create New Web Service** (5 menit)

1. **Dashboard → New +** → **Web Service**

2. **Connect Repository:**
   - Pilih repo **nutrio**
   - Klik **Connect**

3. **Configure Service:**
   ```
   Name: nutriscan-api
   Region: Singapore (terdekat untuk Indonesia)
   Branch: main
   Root Directory: backend
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
   Plan: Free
   ```

4. **Advanced Settings → Environment Variables:**
   - Klik **Add Environment Variable**
   - Key: `USDA_API_KEY`
   - Value: paste your newly rotated USDA API key (do not commit it)
   - Klik **Add**

5. **Create Web Service** (button bawah)

### **Step 4: Wait for Deployment** (5-10 menit)

Render akan:
1. ✅ Clone repo dari GitHub
2. ✅ Install dependencies (`pip install -r requirements.txt`)
3. ✅ Start server (`uvicorn main:app`)
4. ✅ Assign URL: `https://nutriscan-api.onrender.com`

**Monitor di Logs tab:**
```
==> Cloning from https://github.com/...
==> Running 'pip install -r requirements.txt'
==> Collecting fastapi...
==> Starting service...
==> Application startup complete
==> Server is listening on 0.0.0.0:10000
```

### **Step 5: Verify Deployment** (2 menit)

**Test endpoints:**

1. **Health check:**
   ```bash
   curl https://nutriscan-api.onrender.com/health
   
   # Expected response:
   {
     "status": "healthy",
     "model_loaded": false,
     "usda_api_configured": true
   }
   ```

2. **API root:**
   ```bash
   curl https://nutriscan-api.onrender.com/
   
   # Expected response:
   {
     "message": "NutriScan API",
     "version": "1.0.0",
     "status": "running",
     ...
   }
   ```

3. **API Docs (Swagger UI):**
   - Buka browser: `https://nutriscan-api.onrender.com/docs`
   - Test upload image langsung dari UI

4. **Test nutrition endpoint:**
   ```bash
   curl https://nutriscan-api.onrender.com/api/nutrition/apple
   ```

---

## 🎯 Update Frontend untuk Connect ke Backend

### **Update Frontend Environment Variables**

```bash
# Edit frontend/.env
REACT_APP_API_URL=https://nutriscan-api.onrender.com
REACT_APP_USE_MOCK_DATA=false
REACT_APP_SUPABASE_URL=https://vchqmszhyzaqcehaaoqx.supabase.co
REACT_APP_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### **Update API Service**

```typescript
// frontend/src/services/api.ts
const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
const USE_MOCK = process.env.REACT_APP_USE_MOCK_DATA === 'true';

export const analyzeFood = async (imageFile: File): Promise<AnalysisResult> => {
  if (USE_MOCK) {
    // Mock logic
  } else {
    // Real API call
    const formData = new FormData();
    formData.append('file', imageFile);
    
    const response = await fetch(`${API_URL}/api/predict`, {
      method: 'POST',
      body: formData,
    });
    
    return await response.json();
  }
};
```

### **Test Local Connection**

```bash
# Start backend locally
cd backend
uvicorn main:app --reload

# Start frontend
cd frontend
npm start

# Upload image di localhost:3000
# Should connect to localhost:8000
```

---

## 🔧 Troubleshooting

### **Problem: Build Failed**

**Error:** `No such file or directory: requirements.txt`

**Solution:**
```yaml
# render.yaml
services:
  - type: web
    rootDirectory: backend  # ← Add this!
```

---

### **Problem: Import Error**

**Error:** `ModuleNotFoundError: No module named 'fastapi'`

**Solution:**
- Check `requirements.txt` exists
- Verify Build Command: `pip install -r requirements.txt`

---

### **Problem: Port Binding Error**

**Error:** `Address already in use`

**Solution:**
- Render provides `$PORT` environment variable
- Always use: `--port $PORT` in start command
- **NOT**: `--port 8000`

---

### **Problem: CORS Error**

**Error:** `Access-Control-Allow-Origin missing`

**Solution:**
```python
# main.py
ALLOWED_ORIGINS = [
    "https://nutriscan.vercel.app",  # ← Update with your frontend URL
]
```

Then redeploy:
```bash
git add main.py
git commit -m "Update CORS origins"
git push
# Render auto-deploys on push
```

---

### **Problem: Cold Start (First Request Slow)**

**Behavior:** First request takes 30+ seconds

**Why:** Free tier sleeps after 15 minutes idle

**Solutions:**

1. **Keep-alive ping** (cron-job.org):
   ```bash
   # Ping every 10 minutes
   curl https://nutriscan-api.onrender.com/health
   ```

2. **Show loading message:**
   ```javascript
   "⏳ Waking up server... First request may take 30 seconds"
   ```

3. **Upgrade to paid** ($7/month for 24/7 uptime)

---

## 🔄 Auto-Deploy Setup

**Render auto-deploys on every push to main!**

```bash
# Make changes
nano main.py

# Commit and push
git add main.py
git commit -m "Update API endpoint"
git push

# Render automatically:
# 1. Detects push
# 2. Rebuilds
# 3. Deploys
# 4. No downtime!
```

**Disable auto-deploy:**
- Dashboard → Service Settings → Auto-Deploy: Off

---

## 📊 Monitor & Logs

### **View Logs:**
- Dashboard → Your Service → Logs tab
- Real-time streaming logs

### **Metrics:**
- Dashboard → Metrics tab
- CPU, Memory, Request count
- Response time

### **Health Check:**
- Render pings `/health` every 60 seconds
- If unhealthy → auto-restart

---

## 💰 Free Tier Limits

| Resource | Free Tier | Notes |
|----------|-----------|-------|
| **RAM** | 512 MB | Enough untuk FastAPI tanpa model |
| **CPU** | Shared | Adequate untuk 10-100 requests/hour |
| **Build Minutes** | 500 min/month | ~16 deploys |
| **Hours** | 750 hours/month | 24/7 untuk 1 service |
| **Bandwidth** | 100 GB/month | ~100K requests |
| **Cold Start** | After 15 min idle | First request slow |

**Upgrade:** $7/month → 24/7 uptime, faster CPU

---

## ✅ Deployment Checklist

Before deploy:
- [ ] `requirements.txt` has all dependencies
- [ ] `main.py` uses `$PORT` environment variable
- [ ] CORS origins include production frontend URL
- [ ] `.env` NOT committed (use Render env vars)
- [ ] `render.yaml` configured correctly
- [ ] Code pushed to GitHub

After deploy:
- [ ] Service status = "Live" (green)
- [ ] `/health` returns `{"status": "healthy"}`
- [ ] `/docs` shows Swagger UI
- [ ] Test image upload works
- [ ] Check logs for errors
- [ ] Update frontend API_URL
- [ ] Test end-to-end flow

---

## 🚀 Next Steps

1. ✅ Backend deployed dan running
2. ⏭️ Deploy frontend ke Vercel
3. ⏭️ Connect frontend → backend
4. ⏭️ Add ML model (after training)
5. ⏭️ Setup Supabase database

---

## 🆘 Need Help?

**Render Docs:** https://render.com/docs
**FastAPI Docs:** https://fastapi.tiangolo.com
**Support:** Dashboard → Help → Chat Support

**Common Issues:**
- Build fails → Check logs tab
- Service crashes → Check logs for Python errors
- CORS errors → Update `ALLOWED_ORIGINS`
- 404 errors → Check start command and port

---

**Deployment URL:** `https://nutriscan-api.onrender.com`

**Status:** Ready to deploy! 🎉
