# NutriO Deployment Guide

## 🚀 Deploy Backend to Render

### Prerequisites
- GitHub account
- Render account (free tier)
- Code pushed to GitHub

### Step 1: Push to GitHub

```bash
# Initialize git (if not already)
git init

# Add all files
git add .

# Commit
git commit -m "Ready for deployment with CPU-only PyTorch"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/YOUR_USERNAME/nutrio.git

# Push
git push -u origin main
```

### Step 2: Deploy on Render

1. Go to https://render.com
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository
4. Configure:
   - **Name**: `nutrio-backend`
   - **Region**: Singapore (or closest)
   - **Branch**: `main`
   - **Root Directory**: Leave empty (render.yaml handles it)
   - **Environment**: Python 3
   - **Build Command**: `cd backend && pip install -r requirements.txt`
   - **Start Command**: `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free

5. Click **"Create Web Service"**

### Step 3: Wait for Build

Build will take ~10-15 minutes:
- Installing dependencies
- Downloading PyTorch CPU (200 MB)
- Downloading transformers
- Starting server

Watch logs for:
```
✓ Loaded nutrition database: 36 foods
✓ Model loaded successfully
Application startup complete
```

### Step 4: Get API URL

Once deployed, you'll get a URL like:
```
https://nutrio-backend.onrender.com
```

Test it:
```bash
curl https://nutrio-backend.onrender.com/health
```

Should return:
```json
{"status":"healthy","model_loaded":true}
```

---

## 🌐 Deploy Frontend to Vercel

### Step 1: Update Frontend API URL

Edit `frontend/.env.local`:
```bash
NEXT_PUBLIC_API_URL=https://nutrio-backend.onrender.com
```

Commit:
```bash
git add frontend/.env.local
git commit -m "Update API URL for production"
git push
```

### Step 2: Deploy to Vercel

1. Go to https://vercel.com
2. Click **"Import Project"**
3. Connect GitHub repository
4. Configure:
   - **Framework Preset**: Next.js
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `.next`
   
5. Add Environment Variable:
   - **Key**: `NEXT_PUBLIC_API_URL`
   - **Value**: `https://nutrio-backend.onrender.com`

6. Click **"Deploy"**

### Step 3: Get Frontend URL

You'll get a URL like:
```
https://nutrio.vercel.app
```

---

## 📊 Expected Build Sizes

### Backend (Render)
- Dependencies: ~400 MB
  - PyTorch CPU: ~200 MB
  - Transformers: ~100 MB
  - FastAPI + others: ~100 MB
- Model: ~105 MB
- **Total**: ~505 MB ✅ (under 512 MB limit)

### Frontend (Vercel)
- Next.js build: ~15 MB
- Dependencies: ~50 MB
- **Total**: ~65 MB ✅

---

## ⚠️ Important Notes

### Cold Starts
Render free tier has cold starts:
- First request after 15 min inactivity: ~30-60s
- Subsequent requests: <1s

### Model Loading
- Model loads on server startup (~30s)
- If fails, check Render logs

### CORS
Backend already configured for:
- `http://localhost:3000` (local dev)
- `https://*.vercel.app` (production)

---

## 🐛 Troubleshooting

### "Build failed: out of memory"
- Reduce transformers version
- Or use Hugging Face model storage (see DEPLOYMENT_SOLUTIONS.md)

### "Model not found"
- Check model file is committed to Git
- Verify path in logs: `backend/models/model_foodseg(1).pth`

### "CORS error"
- Add your frontend URL to ALLOWED_ORIGINS in main.py
- Redeploy backend

### "Cold start timeout"
- Normal for Render free tier
- Wait 60s and retry
- Or upgrade to paid plan

---

## 🎯 Testing Deployment

### Backend Health Check
```bash
curl https://nutrio-backend.onrender.com/health
```

### Backend Predict Test
```bash
curl -X POST https://nutrio-backend.onrender.com/api/predict \
  -F "file=@test_image.jpg"
```

### Frontend
Open browser:
```
https://nutrio.vercel.app
```

---

## 📝 Next Steps After Deployment

1. ✅ Test all features
2. ✅ Monitor Render logs for errors
3. ✅ Check response times
4. ✅ Update CORS if needed
5. ✅ Share URL with team!

---

## 💰 Cost

- Render Free: $0/month (750 hours)
- Vercel Free: $0/month (unlimited)
- **Total: FREE** ✅

---

## 🔄 Updating After Deployment

```bash
# Make changes
git add .
git commit -m "Update feature X"
git push

# Render & Vercel auto-deploy on push
# Wait 2-5 minutes for new version
```

---

## 📞 Support

If deployment fails:
1. Check Render build logs
2. Verify requirements.txt
3. Test locally first: `uvicorn main:app`
4. See DEPLOYMENT_SOLUTIONS.md for alternatives
