# 🍎 NutriO - AI-Powered Food Recognition & Nutrition Tracker

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-15-black?logo=next.js&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?logo=fastapi&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Backend](https://img.shields.io/badge/Backend-Live-success?logo=render)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)

NutriO adalah aplikasi food recognition berbasis AI yang menggunakan computer vision untuk mengenali makanan dari foto dan memberikan informasi nutrisi lengkap.

## 🌟 Features

- 📸 **Food Recognition**: Upload foto makanan, AI akan mengenali jenis makanannya
- 🧮 **Nutrition Analysis**: Informasi nutrisi lengkap per 100g (kalori, protein, lemak, karbohidrat, dll)
- 📊 **Portion Calibration**: Estimasi porsi berdasarkan ukuran standar
- 🎯 **High Accuracy**: Menggunakan SegFormer model fine-tuned pada Food101 dataset (104 classes)
- ⚡ **Real-time Prediction**: Response cepat dengan confidence score
- 🌐 **Full Stack**: Next.js frontend + FastAPI backend

## 📚 Quick Links

- [🚀 Quick Start Guide](QUICK_START.md) - Deploy dalam 5 menit
- [🧪 Testing Guide](TESTING.md) - Comprehensive testing documentation
- [📋 Deployment Status](DEPLOYMENT_STATUS.md) - Detailed deployment info
- [🛠️ Frontend Deployment](frontend/DEPLOYMENT.md) - Frontend-specific guide
- [📖 API Documentation](https://nutrio-backend-31c2.onrender.com/docs) - Interactive API docs

## 🚀 Live Demo

- **Backend API**: [https://nutrio-backend-31c2.onrender.com](https://nutrio-backend-31c2.onrender.com) ✅ LIVE
- **API Docs**: [https://nutrio-backend-31c2.onrender.com/docs](https://nutrio-backend-31c2.onrender.com/docs) 📚
- **Frontend**: Deploy to Vercel ⚡

[![Deploy to Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/decoisme/NutriO&project-name=nutrio&root-directory=frontend&env=NEXT_PUBLIC_API_URL&envDescription=Backend%20API%20URL&envLink=https://nutrio-backend-31c2.onrender.com)

> **Note**: Backend might take ~30s to wake up on first request (Render free tier)

## 🏗️ Tech Stack

### Backend
- **Framework**: FastAPI
- **ML Model**: SegFormer (Hugging Face Transformers)
- **Model Storage**: Hugging Face Hub
- **Deployment**: Render
- **Language**: Python 3.11

### Frontend
- **Framework**: Next.js 15 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Custom components with Framer Motion
- **Icons**: Lucide React
- **Deployment**: Vercel

## 📦 Project Structure

```
NutriO/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt        # Python dependencies
│   ├── models/
│   │   └── nutrition_db.json   # Nutrition database (36 foods)
│   └── Procfile               # Render configuration
├── frontend/
│   ├── app/                   # Next.js app directory
│   │   ├── page.tsx          # Home page
│   │   ├── scan/             # Food scanner page
│   │   └── layout.tsx        # Root layout
│   ├── components/           # React components
│   │   ├── ui/              # UI components
│   │   └── ...
│   ├── lib/
│   │   └── api.ts           # Backend API client
│   ├── types/               # TypeScript type definitions
│   └── package.json         # Dependencies
├── render.yaml              # Render deployment config
├── runtime.txt             # Python version specification
└── README.md              # This file
```

## 🔧 Local Development

### Quick Setup

Use the automated setup script:

```powershell
# Windows PowerShell
.\dev-setup.ps1 -Install
```

This will:
- ✅ Check Python and Node.js installations
- ✅ Create virtual environments
- ✅ Install all dependencies
- ✅ Create environment files

### Prerequisites
- Python 3.11+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Clone repository:
```bash
git clone https://github.com/decoisme/NutriO.git
cd NutriO/backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set environment variables:
```bash
# .env
HF_MODEL_REPO=decoisme/nutrio-food-model
```

5. Run server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend akan berjalan di `http://localhost:8000`

### Frontend Setup

1. Navigate to frontend:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set environment variables:
```bash
# .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Run development server:
```bash
npm run dev
```

Frontend akan berjalan di `http://localhost:3000`

## 🌐 Deployment

### Backend (Render)

Backend sudah deployed di Render. Untuk deploy ulang atau update:

1. Push ke GitHub main branch
2. Render akan auto-deploy
3. Pastikan environment variables sudah di-set:
   - `PYTHON_VERSION=3.11.9`
   - `HF_MODEL_REPO=decoisme/nutrio-food-model`

### Frontend (Vercel)

Lihat panduan lengkap di [frontend/DEPLOYMENT.md](frontend/DEPLOYMENT.md)

**Quick Deploy:**

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/decoisme/NutriO&project-name=nutrio&root-directory=frontend&env=NEXT_PUBLIC_API_URL&envDescription=Backend%20API%20URL&envLink=https://nutrio-backend-31c2.onrender.com)

**Manual Deploy:**
1. Go to [vercel.com/new](https://vercel.com/new)
2. Import `decoisme/NutriO` repository
3. Set Root Directory: `frontend`
4. Add environment variable:
   - `NEXT_PUBLIC_API_URL=https://nutrio-backend-31c2.onrender.com`
5. Deploy

## 📡 API Endpoints

### Health Check
```http
GET /
```
Response:
```json
{
  "message": "NutriO API",
  "version": "2.0.0",
  "status": "running",
  "model_loaded": true
}
```

### Predict Food
```http
POST /api/predict
Content-Type: multipart/form-data

file: <image_file>
```
Response:
```json
{
  "success": true,
  "food_name": "pizza",
  "confidence": 0.95,
  "nutrition_per_100g": {
    "calories": 266,
    "protein": 11.4,
    "fat": 10.4,
    "carbohydrates": 33.0,
    ...
  },
  "estimated_portion_g": 150,
  "alternatives": [...]
}
```

### API Documentation
Interactive API docs tersedia di: `/docs`

## 🤖 Model Information

- **Architecture**: SegFormer (Semantic Segmentation)
- **Base Model**: `nvidia/segformer-b0-finetuned-ade-512-512`
- **Fine-tuned on**: Food101 dataset
- **Classes**: 104 food categories
- **Model Size**: 14.35 MB
- **Storage**: Hugging Face Hub ([decoisme/nutrio-food-model](https://huggingface.co/decoisme/nutrio-food-model))

## 🗄️ Nutrition Database

Database nutrisi mencakup 36 jenis makanan dengan informasi:
- Kalori
- Protein, Lemak, Karbohidrat
- Serat
- Vitamin (A, C, D, E, K, B-complex)
- Mineral (Kalsium, Zat Besi, Kalium, dll)

Data bersumber dari USDA FoodData Central.

## 🧪 Testing

Test backend deployment:
```bash
# PowerShell
.\test_deployment.ps1

# Or manual test
curl https://nutrio-backend-31c2.onrender.com
```

## 📝 Documentation

- [Frontend Deployment Guide](frontend/DEPLOYMENT.md)
- [Deployment Status](DEPLOYMENT_STATUS.md)
- [API Documentation](https://nutrio-backend-31c2.onrender.com/docs)

## 🐛 Troubleshooting

### Backend tidak response
- **Render free tier**: Backend sleep setelah 15 menit tidak aktif
- **First request**: Membutuhkan ~30 detik untuk "wake up"
- **Solution**: Tunggu request pertama selesai, request berikutnya akan cepat

### CORS Error
- Pastikan frontend domain sudah ditambahkan ke `ALLOWED_ORIGINS` di backend
- Untuk development, `http://localhost:3000` sudah included

### Model tidak load
- Check Render logs: `render logs nutrio-backend`
- Verify environment variable `HF_MODEL_REPO`
- Model akan auto-download dari Hugging Face saat startup

## 🤝 Contributing

Contributions welcome! Silakan buat issue atau pull request.

## 📄 License

MIT License

## 👨‍💻 Author

**Decoisme**
- GitHub: [@decoisme](https://github.com/decoisme)

## 🙏 Acknowledgments

- Food101 dataset untuk training data
- Hugging Face untuk model hosting
- USDA FoodData Central untuk nutrition data
- Render & Vercel untuk free hosting

---

**Made with ❤️ and 🤖 AI**
