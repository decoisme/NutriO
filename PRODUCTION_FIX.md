# 🔧 Production Fix - Environment Variable

## ❌ Current Issue

Your deployment at https://nutrioyeah.vercel.app is trying to connect to `localhost:8000` instead of the production backend.

**Error in Console:**
```
POST http://localhost:8000/api/predict net::ERR_CONNECTION_REFUSED
```

**Root Cause:**
Environment variable `NEXT_PUBLIC_API_URL` was not set during Vercel deployment.

---

## ✅ Quick Fix (5 minutes)

### Step 1: Add Environment Variable

1. Go to: https://vercel.com/dashboard
2. Click on your project: **nutrioyeah**
3. Click **Settings** tab
4. Click **Environment Variables** in left sidebar

### Step 2: Add Variable

1. Click **"Add New"** button
2. Fill in:
   ```
   Key:   NEXT_PUBLIC_API_URL
   Value: https://nutrio-backend-31c2.onrender.com
   ```
3. Select all environments:
   - [x] Production
   - [x] Preview  
   - [x] Development
4. Click **"Save"**

### Step 3: Redeploy

**Option A: Via Dashboard (Recommended)**
1. Go to **Deployments** tab
2. Find the latest deployment
3. Click the **⋯ (three dots)** menu
4. Click **"Redeploy"**
5. Confirm **"Redeploy"**

**Option B: Push to GitHub**
```bash
git commit --allow-empty -m "Trigger redeploy"
git push origin main
```

### Step 4: Wait & Test

1. Wait 2-3 minutes for deployment
2. Visit: https://nutrioyeah.vercel.app
3. Clear browser cache (Ctrl+Shift+R)
4. Test food upload

---

## 🧪 Verification

After redeployment, check:

### 1. Console Check (F12)
```javascript
// Should see production URL, not localhost
POST https://nutrio-backend-31c2.onrender.com/api/predict
```

### 2. Network Tab
- Request URL should be: `https://nutrio-backend-31c2.onrender.com/api/predict`
- Status should be: `200 OK` (after ~5 seconds)
- Response should contain food prediction

### 3. Test Upload
1. Go to Scan page
2. Upload food image (pizza, burger, etc.)
3. Wait for prediction (~5 seconds for first request)
4. Should see:
   - Food name
   - Confidence score
   - Nutrition information

---

## 📝 Detailed Steps with Screenshots

### Adding Environment Variable

**Visual Guide:**

```
Vercel Dashboard
└── Your Project (nutrioyeah)
    └── Settings
        └── Environment Variables
            └── Add New
                ├── Key: NEXT_PUBLIC_API_URL
                ├── Value: https://nutrio-backend-31c2.onrender.com
                └── Environments: [All checked]
```

**Important Notes:**
- ✅ The variable MUST start with `NEXT_PUBLIC_`
- ✅ This makes it available in the browser
- ✅ Apply to all environments
- ✅ Redeploy is REQUIRED after adding

---

## 🔍 Troubleshooting

### Issue: Still getting localhost after redeploy

**Solution:**
1. Clear browser cache completely
2. Try incognito/private window
3. Verify env var in Vercel Settings
4. Check deployment logs for the new value

### Issue: Backend returns 503

**Solution:**
1. This is normal - Render free tier sleeps
2. Wait 30 seconds for first request
3. Subsequent requests will be fast

### Issue: CORS error after fix

**Solution:**
1. Backend already configured for CORS
2. Clear browser cache
3. Wait a few seconds and retry

### Issue: Can't find Environment Variables in Vercel

**Solution:**
1. Make sure you're in the right project
2. Click Settings → Environment Variables (left menu)
3. If not visible, check your Vercel account permissions

---

## 💡 Why This Happened

When you deployed to Vercel, the environment variable was not added during setup.

Next.js uses environment variables at **build time**, so:
- Build reads `.env.local` (which has localhost)
- If `NEXT_PUBLIC_API_URL` not set in Vercel, it falls back to default
- Result: production uses localhost URL ❌

**After fix:**
- Vercel sets `NEXT_PUBLIC_API_URL` at build time
- Next.js uses production backend URL ✅
- API calls work correctly ✅

---

## 📊 Expected Result

**Before Fix:**
```javascript
API_URL = "http://localhost:8000" // ❌ Wrong
```

**After Fix:**
```javascript
API_URL = "https://nutrio-backend-31c2.onrender.com" // ✅ Correct
```

---

## ✅ Success Checklist

After completing the fix:

- [ ] Environment variable added in Vercel
- [ ] All environments selected (Production, Preview, Development)
- [ ] Redeployed successfully
- [ ] Browser cache cleared
- [ ] Console shows production URL (not localhost)
- [ ] Can upload image
- [ ] Prediction works
- [ ] Nutrition data displays

---

## 🎯 Quick Reference

**Environment Variable:**
```
NEXT_PUBLIC_API_URL=https://nutrio-backend-31c2.onrender.com
```

**Vercel Dashboard:**
```
https://vercel.com/dashboard → nutrioyeah → Settings → Environment Variables
```

**Test URL:**
```
https://nutrioyeah.vercel.app
```

**Backend URL:**
```
https://nutrio-backend-31c2.onrender.com
```

---

## 📞 Need Help?

If still having issues:

1. Check Vercel deployment logs
2. Check browser console (F12)
3. Verify backend is running: https://nutrio-backend-31c2.onrender.com
4. Try different browser or incognito mode

---

## 🎉 After Fix

Once working, you should see:

1. ✅ Upload food image
2. ✅ Loading spinner (3-5 seconds)
3. ✅ Food name displayed (e.g., "pizza")
4. ✅ Confidence score (e.g., "95%")
5. ✅ Full nutrition breakdown
6. ✅ No console errors

**Your app will be fully functional!** 🚀

---

**Last Updated**: 2024-12-15  
**Issue**: Missing environment variable  
**Fix Time**: 5 minutes  
**Status**: ⚡ Ready to fix
