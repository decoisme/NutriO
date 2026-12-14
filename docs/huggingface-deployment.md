# Hugging Face Spaces Deployment Guide

Deploy NutriO backend to Hugging Face Spaces (Free, 2GB RAM)

---

## Prerequisites

1. ✅ Hugging Face account: https://huggingface.co/join
2. ✅ Git installed
3. ✅ Python installed

---

## Step 1: Install HF CLI

```bash
pip install huggingface-hub
```

## Step 2: Login to HF

```bash
huggingface-cli login
```

Paste your **Access Token** from: https://huggingface.co/settings/tokens

---

## Step 3: Deploy dengan Script

### Windows (PowerShell):
```powershell
.\deploy_to_hf.ps1
```

### Mac/Linux:
```bash
chmod +x deploy_to_hf.sh
./deploy_to_hf.sh
```

Script akan:
1. ✅ Check login
2. ✅ Create Space
3. ✅ Copy backend files
4. ✅ Push to HF

---

## Step 4: Upload Model Files

Karena model 91MB terlalu besar untuk git push, upload manual:

### Option A: Via Web UI (RECOMMENDED)

1. Go to: `https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api/tree/main`
2. Click **+ Add file** → **Upload files**
3. Create folder `models/`
4. Upload:
   - `backend/models/food_classifier.pth` (91MB)
   - `backend/models/class_names.json`
5. Commit files

### Option B: Via Git LFS (Advanced)

```bash
# In HF Space repo
git lfs install
git lfs track "models/*.pth"
git add .gitattributes
git add models/food_classifier.pth
git add models/class_names.json
git commit -m "Add model files"
git push
```

---

## Step 5: Verify Deployment

### Check Build Status

Go to: `https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api`

Wait for:
```
Building...
⏳ Building image... (2-3 minutes)
✅ Running
```

### Test API

```bash
# Health check
curl https://YOUR_USERNAME-nutrio-api.hf.space/health

# Should return:
# {"status":"healthy","model_loaded":true,"usda_api_configured":true}
```

### Test Upload

```bash
curl -X POST \
  -F "file=@test_image.jpg" \
  https://YOUR_USERNAME-nutrio-api.hf.space/api/predict
```

---

## Step 6: Update Frontend

Update `frontend/.env`:

```env
REACT_APP_API_URL=https://YOUR_USERNAME-nutrio-api.hf.space
```

**Replace** `YOUR_USERNAME` with your HF username!

Example:
```env
REACT_APP_API_URL=https://decoisme-nutrio-api.hf.space
```

Then redeploy frontend to Vercel:

```bash
cd frontend
git add .env
git commit -m "Update API URL to HF Spaces"
git push
```

Vercel will auto-deploy!

---

## Troubleshooting

### Build Failed

**Check logs:**
1. Go to Space → **Logs** tab
2. Look for errors

**Common issues:**
- Missing dependencies → Check `requirements.txt`
- Python version mismatch → Set to 3.11 in `README.md` metadata
- Model files missing → Upload to `models/` folder

### Model Not Loading

**Check:**
1. Files uploaded to `models/` folder?
2. File names correct: `food_classifier.pth` and `class_names.json`?
3. Check Space logs for download errors

**Fix:**
```bash
# In Space, check if files exist
ls -lh models/

# Should show:
# food_classifier.pth (91MB)
# class_names.json (2KB)
```

### API Returns 502/503

**Cause:** Space is sleeping (free tier sleeps after 15 min idle)

**Fix:** 
- First request wakes it up (~10-15 seconds)
- Upgrade to Persistent Hardware ($9/month) to prevent sleep

### CORS Errors

Frontend can't access API → Check Space settings:

1. Go to Space **Settings**
2. Enable **Public** access
3. Save

---

## Cost

| Feature | Free Tier | Paid Tier |
|---------|-----------|-----------|
| RAM | 2GB | 16GB |
| Storage | 50GB | Unlimited |
| Sleep | After 15min | Never |
| Cost | $0 | $9-69/month |

**For academic project:** Free tier is sufficient!

---

## Alternative: Use Existing Model Download

Instead of uploading model manually, Space can download from GitHub Release on startup.

Already implemented in `main.py`:

```python
@app.on_event("startup")
async def startup_event():
    # Downloads from GitHub Release if not found
    if not os.path.exists(model_path):
        import download_model
        download_model.main()
```

**Pros:**
- No manual upload needed
- Auto-download on first startup

**Cons:**
- Slower first startup (~2-3 minutes)
- Requires GitHub Release to be public

---

## Summary

1. ✅ Install HF CLI: `pip install huggingface-hub`
2. ✅ Login: `huggingface-cli login`
3. ✅ Run: `.\deploy_to_hf.ps1` (Windows) or `./deploy_to_hf.sh` (Mac/Linux)
4. ✅ Upload model files to `models/` folder via web UI
5. ✅ Wait for build (~2-3 minutes)
6. ✅ Update frontend `.env` with HF Space URL
7. ✅ Redeploy frontend to Vercel
8. ✅ Test API: `curl https://YOUR_USERNAME-nutrio-api.hf.space/health`

**Your app is now deployed!** 🎉

Frontend (Vercel) → Backend (HF Spaces) → All FREE!

---

## Support

**Issues?** Check:
- Space logs: `https://huggingface.co/spaces/YOUR_USERNAME/nutrio-api/logs`
- HF Docs: https://huggingface.co/docs/hub/spaces
- NutriO Repo: https://github.com/decoisme/NutriO/issues
