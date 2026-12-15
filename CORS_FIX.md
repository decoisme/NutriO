# 🔧 CORS Error - Fixed & Action Required

## ❌ Error You Saw

```
Access to XMLHttpRequest at 'https://nutrio-backend-31c2.onrender.com/api/predict' 
from origin 'https://nutrioyeah.vercel.app' has been blocked by CORS policy: 
No 'Access-Control-Allow-Origin' header is present on the requested resource.
```

## ✅ What Was Fixed

**Backend CORS Configuration Updated:**
```python
# Before (didn't work):
allow_origins=["http://localhost:3000", "https://*.vercel.app", "*"]
allow_credentials=True  # ❌ Not allowed with wildcard

# After (works):
allow_origins=["*"]  # ✅ Allow all origins
allow_credentials=False  # ✅ Required for wildcard
```

**Code pushed and deploying to Render now.**

---

## 🎯 Action Required - 3 Steps

### Step 1: Wait for Backend Deployment (3-5 minutes)

**Check deployment status:**
1. Go to: https://dashboard.render.com
2. Click: `nutrio-backend-31c2`
3. Watch: Logs tab

**Look for:**
- ✅ "Loading model from: .../model_foodseg2.pth"
- ✅ "Model loaded successfully"
- ✅ "Application startup complete"

---

### Step 2: Add Environment Variable in Vercel

**This is REQUIRED - frontend still uses localhost!**

**Steps:**
1. Go to: https://vercel.com/dashboard
2. Click: `nutrioyeah` project
3. Click: **Settings** tab (left sidebar)
4. Click: **Environment Variables**
5. Click: **Add New** button

**Enter exactly:**
```
Key:   NEXT_PUBLIC_API_URL
Value: https://nutrio-backend-31c2.onrender.com
```

**Important:**
- Check ALL 3 checkboxes:
  - ☑ Production
  - ☑ Preview
  - ☑ Development

6. Click: **Save**

---

### Step 3: Redeploy Frontend

**After saving environment variable:**

1. Click: **Deployments** tab (top menu)
2. Find: Latest deployment (top of list)
3. Click: **⋯** (three dots menu)
4. Click: **Redeploy**
5. Confirm: **Redeploy**
6. Wait: 2-3 minutes

---

## ✅ Verification

**After both deployments complete:**

1. Visit: https://nutrioyeah.vercel.app
2. Clear cache: **Ctrl+Shift+R** (hard refresh)
3. Open Console: **F12** → **Network** tab
4. Navigate to: **Scan** page
5. Upload: Food image
6. Check Network: Should see POST to `nutrio-backend-31c2.onrender.com`
7. Status: Should be **200 OK**
8. Result: Prediction displays!

---

## 📊 What Each Fix Does

| Issue | Fix | Why Needed |
|-------|-----|------------|
| CORS Error | Backend: allow_origins=['*'] | Browser blocks cross-origin requests by default |
| Frontend uses localhost | Vercel: NEXT_PUBLIC_API_URL env var | Tells frontend where production backend is |
| Env var not applied | Redeploy frontend | Next.js injects env vars at build time |

---

## 💡 Why Both Are Required

**CORS Fix (Backend)**:
- Allows backend to **accept** requests from your frontend domain
- Browser security requirement
- Without this: Request is blocked before it reaches backend

**Environment Variable (Frontend)**:
- Tells frontend **where** to send requests
- Currently hardcoded to localhost:8000
- Without this: Requests go to localhost (which doesn't exist in production)

**Both must be fixed for it to work!**

---

## ⏱ Timeline

```
Now:          Backend deploying (CORS fixed)
              ↓ wait 3-5 min

+5 min:       Add env var in Vercel
              ↓ takes 1 min

+6 min:       Redeploy frontend
              ↓ wait 2-3 min

+9 min:       Test and it works! ✅
```

---

## 🧪 Test Cases After Fix

Upload these and verify correct predictions:

| Image | Expected Prediction |
|-------|-------------------|
| Pizza | Pizza |
| Burger | Hamburger |
| Apple | Apple |
| Rice | Rice |
| Pasta | Pasta |
| Chicken | Chicken |

**Should NOT predict "apple" for everything!**

---

## 🆘 If Still Not Working

### Issue: Still getting CORS error after deployment

**Check:**
1. Backend deployment completed? (check Render logs)
2. Try direct: https://nutrio-backend-31c2.onrender.com
3. Wait 30 seconds (backend wakes up from sleep)

### Issue: Still connects to localhost

**Check:**
1. Environment variable added in Vercel?
2. Frontend redeployed AFTER adding env var?
3. Clear browser cache (Ctrl+Shift+R)
4. Try incognito mode

### Issue: 404 or 500 errors

**Check:**
1. Backend logs in Render dashboard
2. Model loaded successfully?
3. Try test at: /docs endpoint

---

## 📞 Quick Reference

| Service | URL |
|---------|-----|
| Backend | https://nutrio-backend-31c2.onrender.com |
| Backend Docs | https://nutrio-backend-31c2.onrender.com/docs |
| Frontend | https://nutrioyeah.vercel.app |
| Render Dashboard | https://dashboard.render.com |
| Vercel Dashboard | https://vercel.com/dashboard |

---

**Last Updated**: 2024-12-16  
**Status**: 🔄 Backend deploying | Frontend needs env var + redeploy  
**ETA to working**: ~10 minutes from now
