# 🚀 Vercel Deployment Guide - Step by Step

## ✅ Pre-Deployment Checklist

Before you start, verify:

- [x] Backend is live at https://nutrio-backend-31c2.onrender.com
- [x] Frontend build passes locally (`npm run build`)
- [x] All code pushed to GitHub
- [x] vercel.json schema is valid
- [x] You have a Vercel account (free tier is fine)

---

## 📋 Deployment Steps

### Step 1: Access Vercel Dashboard

1. Open your browser and go to: **https://vercel.com/new**
2. Sign in with your GitHub account (if not already)

### Step 2: Import Repository

1. You'll see a list of your GitHub repositories
2. Find **`decoisme/NutriO`** in the list
3. Click **"Import"** button next to it

   > If you don't see it, click "Add GitHub Account" or "Adjust GitHub App Permissions"

### Step 3: Configure Project Settings

Vercel will show a configuration screen:

#### Basic Settings (Auto-detected)
- **Framework Preset**: Next.js ✅ (auto-detected)
- **Build Command**: `npm run build` ✅ (auto-detected)
- **Output Directory**: `.next` ✅ (auto-detected)
- **Install Command**: `npm install` ✅ (auto-detected)

#### ⚠️ IMPORTANT: Root Directory
- Click on **"Root Directory"** dropdown
- Select: **`frontend`**
- Click **"Continue"**

### Step 4: Add Environment Variables

This is **CRITICAL** for the app to work:

1. Scroll down to **"Environment Variables"** section
2. Click **"Add"** or expand the section
3. Add the following:

   **Variable 1:**
   ```
   Key:   NEXT_PUBLIC_API_URL
   Value: https://nutrio-backend-31c2.onrender.com
   ```

4. **Apply to all environments** (check all boxes):
   - [x] Production
   - [x] Preview
   - [x] Development

5. Click **"Add"** to save the variable

### Step 5: Deploy

1. Review all settings one more time:
   - Root Directory: `frontend` ✅
   - Environment Variable: `NEXT_PUBLIC_API_URL` added ✅

2. Click the big **"Deploy"** button

3. Wait for deployment (usually 2-3 minutes)

   You'll see:
   - 🔄 Building...
   - 📦 Uploading...
   - ✅ Deployment Ready!

### Step 6: Verify Deployment

Once deployment completes:

1. **Click on the deployment URL** (e.g., `nutrio-frontend.vercel.app`)

2. **Check homepage loads**
   - Should see NutriO branding
   - Navigation menu visible
   - No console errors (F12)

3. **Test scan page**
   - Navigate to `/scan`
   - Upload a food image
   - Verify prediction works

4. **Check API connectivity**
   - Open browser console (F12)
   - Check Network tab
   - Should see requests to `nutrio-backend-31c2.onrender.com`
   - Should get 200 responses

---

## 🎯 Expected Results

### Successful Deployment

```
✅ Build completed successfully
✅ No build errors
✅ Deployment URL active
✅ Homepage loads in <2 seconds
✅ API requests successful
✅ No CORS errors
```

### Your Deployment URL

After deployment, you'll get a URL like:
- `https://nutrio.vercel.app` (if you set a project name)
- `https://nutrio-frontend.vercel.app`
- `https://nutrio-username.vercel.app`

**Save this URL** - this is your production frontend!

---

## 🐛 Troubleshooting

### Issue 1: Build Fails

**Error**: "Build failed" or "Command failed"

**Solutions**:
1. Check build logs in Vercel dashboard
2. Verify `package.json` dependencies
3. Try locally: `cd frontend && npm run build`
4. Check for TypeScript errors

### Issue 2: Environment Variable Not Working

**Error**: API calls fail or go to wrong URL

**Solutions**:
1. Go to Vercel Dashboard → Your Project → Settings → Environment Variables
2. Verify `NEXT_PUBLIC_API_URL` is set correctly
3. Make sure it's applied to "Production"
4. Redeploy: Deployments → ⋯ → Redeploy

### Issue 3: CORS Error

**Error**: "Access-Control-Allow-Origin" error in console

**Solutions**:
1. Backend already configured for CORS
2. If still happening, add your Vercel domain to backend CORS
3. Wait ~30 seconds for Render backend to wake up (first request)

### Issue 4: 404 on Routes

**Error**: `/scan` or other routes return 404

**Solutions**:
1. Verify Root Directory is set to `frontend`
2. Check Next.js app structure is correct
3. Redeploy with correct root directory

### Issue 5: Slow Backend Response

**Error**: First prediction takes 30+ seconds

**Expected Behavior**: This is normal!
- Render free tier sleeps after 15 minutes of inactivity
- First request wakes it up (~30 seconds)
- Subsequent requests are fast (<5 seconds)

---

## 🔧 Post-Deployment Configuration

### Add Custom Domain (Optional)

1. Go to Vercel Dashboard → Your Project → Settings → Domains
2. Click "Add"
3. Enter your custom domain
4. Follow DNS configuration instructions

### Enable Analytics (Optional)

1. Go to Vercel Dashboard → Your Project → Analytics
2. Click "Enable Vercel Analytics"
3. Free tier includes basic analytics

### Setup Automatic Deployments

Already configured! ✅
- Every push to `main` branch auto-deploys to production
- Pull requests create preview deployments

---

## 📊 Deployment Checklist

After successful deployment, verify:

- [ ] Homepage loads successfully
- [ ] Navigation works (home, scan, etc.)
- [ ] Scan page accessible
- [ ] Image upload works
- [ ] Can predict food from image
- [ ] Nutrition data displays correctly
- [ ] No console errors (F12)
- [ ] Mobile responsive (test on phone)
- [ ] Backend API connects (check Network tab)
- [ ] Reasonable load times (<3s for pages)

---

## 🎉 Success Criteria

Your deployment is successful when:

1. ✅ Vercel shows "Deployment Ready"
2. ✅ Frontend URL is accessible
3. ✅ All pages load without errors
4. ✅ Food prediction works end-to-end
5. ✅ Nutrition information displays
6. ✅ Mobile and desktop responsive

---

## 📱 Testing Checklist

### Desktop Testing
- [ ] Chrome/Edge
- [ ] Firefox
- [ ] Safari (if on Mac)

### Mobile Testing
- [ ] Mobile browser (Chrome/Safari)
- [ ] Different screen sizes
- [ ] Touch interactions work

### Functionality Testing
- [ ] Upload food image (pizza, burger, salad, etc.)
- [ ] Get prediction result
- [ ] See confidence score
- [ ] View nutrition breakdown
- [ ] Check alternative predictions

---

## 🔗 Important URLs

After deployment, bookmark these:

| Service | URL |
|---------|-----|
| **Frontend (Production)** | `https://your-app.vercel.app` |
| **Backend API** | https://nutrio-backend-31c2.onrender.com |
| **API Documentation** | https://nutrio-backend-31c2.onrender.com/docs |
| **Vercel Dashboard** | https://vercel.com/dashboard |
| **GitHub Repository** | https://github.com/decoisme/NutriO |

---

## 🛠️ Maintenance

### Updating Your App

**Code Changes:**
1. Make changes locally
2. Commit and push to GitHub
3. Vercel auto-deploys (takes 2-3 minutes)

**Environment Variables:**
1. Vercel Dashboard → Settings → Environment Variables
2. Update value
3. Redeploy (Deployments → ⋯ → Redeploy)

**Rollback:**
1. Vercel Dashboard → Deployments
2. Find previous successful deployment
3. Click ⋯ → Promote to Production

---

## 💡 Tips

1. **First Load**: Backend might take ~30s to wake up (Render free tier)
2. **Performance**: Frontend is fast thanks to Vercel's edge network
3. **Monitoring**: Check Vercel Analytics for usage stats
4. **Logs**: View real-time logs in Vercel Dashboard → Deployments → Click deployment → Logs
5. **Preview**: Every pull request gets a preview URL automatically

---

## 📞 Support

If you encounter issues:

1. Check **TESTING.md** for debugging steps
2. Check **DEPLOYMENT_STATUS.md** for current status
3. View Vercel build logs for errors
4. Check Render logs for backend issues
5. Review GitHub Issues for similar problems

---

## 🎊 Congratulations!

Once deployed, you have:

- ✅ Full-stack AI app in production
- ✅ Automatic deployments on push
- ✅ HTTPS security enabled
- ✅ Global CDN (fast worldwide)
- ✅ Scalable infrastructure
- ✅ Zero-config deployment

**Share your app with the world! 🌍**

---

**Last Updated**: 2024-12-15  
**Version**: 1.0  
**Status**: Production Ready ✅
