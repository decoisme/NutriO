# ⚡ NutriO - Quick Start Guide

## 🎯 Deploy Frontend ke Vercel (5 Menit)

### Method 1: One-Click Deploy (Tercepat)

Klik tombol di bawah untuk instant deploy:

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/decoisme/NutriO&project-name=nutrio&root-directory=frontend)

**Jangan lupa set environment variable:**
- **Key**: `NEXT_PUBLIC_API_URL`
- **Value**: `https://nutrio-backend-31c2.onrender.com`

### Method 2: Via Vercel Dashboard

1. **Buka**: https://vercel.com/new
2. **Import**: Repository `decoisme/NutriO`
3. **Configure**:
   - Root Directory: `frontend`
   - Framework: Next.js (auto-detect)
4. **Environment Variables**:
   ```
   NEXT_PUBLIC_API_URL=https://nutrio-backend-31c2.onrender.com
   ```
5. **Deploy** ✨

### Method 3: Via CLI

```bash
cd frontend
vercel login
vercel --prod
```

Saat ditanya environment variables, masukkan:
```
NEXT_PUBLIC_API_URL=https://nutrio-backend-31c2.onrender.com
```

---

## ✅ Setelah Deploy

### 1. Test Backend
Pastikan backend running:
```bash
curl https://nutrio-backend-31c2.onrender.com
```

Expected response:
```json
{
  "message": "NutriO API",
  "version": "2.0.0",
  "status": "running",
  "model_loaded": true
}
```

### 2. Test Frontend
1. Buka URL Vercel kamu (misal: `nutrio-frontend.vercel.app`)
2. Navigate ke halaman **Scan**
3. Upload foto makanan
4. Lihat hasil prediksi dan nutrition info

### 3. Check API Connection
Buka browser console (F12), pastikan tidak ada CORS errors atau failed requests.

---

## 🔧 Troubleshooting

### Backend Response Lambat (First Request)
**Problem**: Request pertama ke backend lambat (~30s)  
**Solution**: Ini normal, Render free tier "sleep" setelah idle. Request berikutnya akan cepat.

### CORS Error
**Problem**: `Access-Control-Allow-Origin` error  
**Solution**: Backend sudah configure untuk allow all origins. Pastikan URL backend benar.

### Environment Variable Tidak Terbaca
**Problem**: Frontend tidak connect ke backend  
**Solution**: 
1. Check di Vercel Dashboard → Settings → Environment Variables
2. Pastikan `NEXT_PUBLIC_API_URL` ada dan benar
3. Redeploy: Vercel Dashboard → Deployments → ... → Redeploy

### Build Error di Vercel
**Problem**: Build failed  
**Solution**:
1. Check build logs di Vercel
2. Pastikan `package.json` dependencies benar
3. Try: Vercel Dashboard → Settings → General → Node.js Version → 18.x

---

## 📱 Testing Checklist

Setelah deployment, test fitur-fitur berikut:

- [ ] Homepage loads correctly
- [ ] Navigate to Scan page
- [ ] Upload image (test dengan gambar makanan)
- [ ] Get prediction result with confidence score
- [ ] See nutrition information
- [ ] Check alternative predictions
- [ ] Responsive design (mobile & desktop)

---

## 🎉 You're Done!

Frontend sudah deployed dan connected ke backend!

**URLs:**
- Frontend: `https://your-app.vercel.app`
- Backend: `https://nutrio-backend-31c2.onrender.com`
- API Docs: `https://nutrio-backend-31c2.onrender.com/docs`

---

## 📚 Next Steps

1. **Custom Domain**: Setup custom domain di Vercel
2. **Analytics**: Enable Vercel Analytics
3. **Monitoring**: Setup error tracking (Sentry, etc)
4. **Database**: Connect Supabase untuk user data
5. **Improvements**: Add more features, improve UI/UX

---

## 💡 Tips

- **Render Free Tier**: Backend sleep after 15 min idle, first request wakes it
- **Vercel Free Tier**: Unlimited bandwidth, 100GB-hours compute
- **Model Size**: 14.35 MB, downloads from Hugging Face on backend startup
- **Supported Food**: 104 classes dari Food101 dataset

---

## 🆘 Need Help?

- Check [DEPLOYMENT_STATUS.md](DEPLOYMENT_STATUS.md) untuk status lengkap
- Check [frontend/DEPLOYMENT.md](frontend/DEPLOYMENT.md) untuk detailed guide
- Check backend logs di Render dashboard
- Check build logs di Vercel dashboard

---

**Happy Deploying! 🚀**
