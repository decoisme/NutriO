# NutriO Frontend Deployment Guide

## Deploy ke Vercel

### Option 1: Via Vercel Dashboard (Recommended)

1. Buka https://vercel.com/new
2. Import repository GitHub: `decoisme/NutriO`
3. Configure project:
   - **Framework Preset**: Next.js
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build` (default)
   - **Output Directory**: `.next` (default)
   - **Install Command**: `npm install` (default)

4. Add Environment Variable:
   - **Key**: `NEXT_PUBLIC_API_URL`
   - **Value**: `https://nutrio-backend-31c2.onrender.com`

5. Click **Deploy**

### Option 2: Via Vercel CLI

```bash
# Login to Vercel (hanya sekali)
vercel login

# Navigate to frontend directory
cd frontend

# Deploy to production
vercel --prod
```

## Environment Variables

### Production (.env.production)
```
NEXT_PUBLIC_API_URL=https://nutrio-backend-31c2.onrender.com
```

### Development (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Backend URL

Backend API: https://nutrio-backend-31c2.onrender.com

### Available Endpoints:
- `GET /` - Health check
- `POST /api/predict` - Predict food from image
- `POST /api/calibrate` - Calibrate portion size
- `GET /api/nutrition/{food_id}` - Get nutrition data

## Post-Deployment Testing

Setelah deploy, test endpoint berikut:

1. Health check:
   ```bash
   curl https://your-frontend-url.vercel.app
   ```

2. Test prediction (via frontend UI):
   - Upload food image
   - Check console untuk API calls
   - Verify response dari backend

## Troubleshooting

### CORS Issues
Jika ada CORS error, pastikan backend sudah configure CORS untuk allow frontend domain Vercel.

### API Connection Failed
- Pastikan backend Render masih running
- Check environment variable `NEXT_PUBLIC_API_URL` sudah benar
- Verify backend URL accessible: https://nutrio-backend-31c2.onrender.com

### Build Failed
- Check build logs di Vercel dashboard
- Pastikan semua dependencies di `package.json` sudah benar
- Verify Node.js version compatibility

## Notes

- Frontend akan auto-deploy setiap kali ada push ke `main` branch
- Vercel provides automatic HTTPS
- Domain default: `nutrio-frontend.vercel.app` (atau similar)
- Custom domain bisa di-setup di Vercel dashboard
