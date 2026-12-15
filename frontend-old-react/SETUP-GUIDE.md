# Frontend Setup Guide - Step by Step

Panduan lengkap untuk setup frontend NutriScan dari awal.

## Prerequisites

✅ Node.js versi 16 atau lebih baru  
✅ npm atau yarn  
✅ Code editor (VS Code recommended)  
✅ Akun Supabase (gratis)

---

## Step 1: Install Dependencies

```powershell
# Pastikan kamu berada di folder frontend
cd frontend

# Install semua dependencies
npm install

# Ini akan install:
# - React 18 + React DOM
# - TypeScript
# - Supabase client
# - Axios
# - Tailwind CSS
# - Dan lainnya
```

**Expected output:**
```
added 1500+ packages in 30s
```

---

## Step 2: Setup Supabase

### 2.1 Buat Project Supabase

1. Buka https://supabase.com
2. Sign up / Log in
3. Klik "New Project"
4. Isi:
   - **Project name:** nutriscan (atau nama lain)
   - **Database Password:** (save this password!)
   - **Region:** Southeast Asia (Singapore) - terdekat dengan Indonesia
   - **Pricing Plan:** Free
5. Klik "Create new project"
6. Tunggu ~2 menit sampai project siap

### 2.2 Get API Credentials

1. Di dashboard project, klik **Settings** (⚙️ di sidebar)
2. Klik **API** di sidebar settings
3. Copy dua nilai ini:
   - **Project URL** (e.g., `https://abc...xyz.supabase.co`)
   - **anon public** key (panjang, copy semua)

### 2.3 Setup Database Schema

1. Di dashboard Supabase, klik **SQL Editor** di sidebar
2. Klik "New Query"
3. Copy seluruh isi file `../docs/database/supabase-schema.sql`
4. Paste ke SQL Editor
5. Klik "Run" atau tekan F5
6. Jika sukses, akan muncul pesan "Database schema created successfully!"

---

## Step 3: Configure Environment Variables

### 3.1 Create `.env` file

```powershell
# Copy template
cp .env.example .env

# Atau manual: buat file .env di folder frontend/
```

### 3.2 Edit `.env` file

Buka `.env` dengan editor dan isi:

```bash
# Supabase Configuration
REACT_APP_SUPABASE_URL=https://your-project-id.supabase.co
REACT_APP_SUPABASE_ANON_KEY=your-very-long-anon-key-here

# Backend API (nanti diisi setelah backend ready)
REACT_APP_API_URL=http://localhost:8000

# Feature Flags
REACT_APP_USE_MOCK_DATA=true
```

**⚠️ PENTING:**
- Ganti `your-project-id` dengan URL project Supabase kamu
- Ganti `your-very-long-anon-key-here` dengan anon key dari Supabase
- `REACT_APP_USE_MOCK_DATA=true` artinya akan pakai mock data dulu (backend belum siap)

---

## Step 4: Run Development Server

```powershell
npm start
```

**Expected output:**
```
Compiled successfully!

You can now view nutriscan-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.1.x:3000
```

Browser akan otomatis buka ke http://localhost:3000

---

## Step 5: Test the Application

### Test 1: Upload Image
1. Drag & drop gambar makanan (atau klik "Browse Files")
2. Pilih gambar (JPEG/PNG)
3. Klik "Analyze Food & Get Nutrition"
4. Tunggu ~2 detik (simulasi AI processing)
5. ✅ Hasil prediksi akan muncul (mock data: Pizza, Burger, Salad, atau Rice random)

### Test 2: Calibration
1. Setelah hasil prediksi muncul
2. Klik "Calibrate Portion Size"
3. Pilih reference object (misal: Coin)
4. Input diameter (default 24mm)
5. Klik "Apply Calibration"
6. ✅ Portion size dan nutrition akan update

### Test 3: Save Meal
1. Klik "Save to Meal History"
2. ✅ Alert muncul: "Meal saved to history!"
3. Klik "History" di header
4. ✅ Meal yang baru disave muncul di list

### Test 4: Meal History
1. Klik "History" di navigation
2. ✅ Summary total calories, protein, carbs, fat muncul
3. Klik meal untuk expand details
4. Klik "Delete Meal" untuk hapus
5. ✅ Meal terhapus dari list

---

## Step 6: Verify Supabase Connection

### Check Database
1. Buka Supabase Dashboard
2. Klik **Table Editor** di sidebar
3. Pilih table `meals`
4. ✅ Kamu harus lihat meal yang kamu save tadi

Jika tidak ada data:
- Check `.env` file (URL dan key benar?)
- Restart development server: `Ctrl+C` lalu `npm start` lagi
- Check browser console (F12) untuk error

---

## Common Issues & Solutions

### Issue 1: "Module not found"
```
Error: Cannot find module 'react'
```

**Solution:**
```powershell
rm -rf node_modules package-lock.json
npm install
```

### Issue 2: "Supabase client error"
```
Error: supabaseUrl and supabaseAnonKey are required
```

**Solution:**
- Check `.env` file ada dan terisi benar
- Restart dev server (`npm start`)
- Pastikan `.env` di root folder `frontend/`

### Issue 3: "Tailwind styles not applying"
```powershell
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
npm start
```

### Issue 4: Port 3000 already in use
```
Error: Port 3000 is already in use
```

**Solution:**
```powershell
# Kill proses di port 3000
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Atau gunakan port lain
set PORT=3001
npm start
```

---

## Development Workflow

### Daily Development
```powershell
# 1. Pull latest code
git pull origin develop

# 2. Install any new dependencies
npm install

# 3. Start dev server
npm start

# 4. Make changes, save files
# Browser auto-reloads on save

# 5. Commit and push
git add .
git commit -m "feat: add new feature"
git push origin feature/your-feature-name
```

### Before Pushing Code
```powershell
# 1. Build untuk check error
npm run build

# 2. Fix any build errors

# 3. Then commit
git add .
git commit -m "your message"
git push
```

---

## Project Structure Understanding

```
frontend/
├── public/
│   └── index.html          # HTML template
│
├── src/
│   ├── components/         # React components
│   │   ├── Header.tsx      # Top navigation
│   │   ├── UploadScreen.tsx    # Upload UI
│   │   ├── ResultsScreen.tsx   # Prediction results
│   │   ├── CalibrationPanel.tsx # Calibration modal
│   │   └── MealHistory.tsx     # History page
│   │
│   ├── services/
│   │   ├── api.ts          # Backend API calls (mock mode available)
│   │   └── supabaseService.ts  # Database operations
│   │
│   ├── lib/
│   │   └── supabase.ts     # Supabase client setup
│   │
│   ├── types/
│   │   └── index.ts        # TypeScript type definitions
│   │
│   ├── utils/
│   │   ├── nutrition.ts    # Nutrition calculations
│   │   └── format.ts       # Formatting helpers
│   │
│   ├── App.tsx             # Main app component (state management)
│   ├── index.tsx           # Entry point
│   └── index.css           # Global styles
│
├── .env                    # Environment variables (create this)
├── .env.example            # Template for .env
├── package.json            # Dependencies
├── tsconfig.json           # TypeScript config
└── tailwind.config.js      # Tailwind config
```

---

## Mock Data vs Real Backend

### Mock Mode (Current - for UI development)

**When:** Backend/ML model belum ready

**How it works:**
- `REACT_APP_USE_MOCK_DATA=true` in `.env`
- `services/api.ts` returns mock data
- Random food predictions (Pizza, Burger, Salad, Rice)
- Simulated delays (2s prediction, 1s calibration)

**Pros:**
- ✅ Bisa develop UI tanpa tunggu backend
- ✅ Semua fitur bisa ditest
- ✅ No dependency on backend team

### Real Backend Mode (Future)

**When:** Backend API ready with ML model

**Setup:**
```bash
# Edit .env
REACT_APP_USE_MOCK_DATA=false
REACT_APP_API_URL=http://localhost:8000  # or backend URL
```

**Changes needed:**
- Backend harus running
- Endpoints `/api/predict` dan `/api/calibrate` harus available
- Backend harus return data sesuai TypeScript types

---

## Next Steps

1. ✅ **UI Development Complete** - Sudah bisa digunakan dengan mock data
2. ⏳ **Backend Integration** - Tunggu ML model ready dari rekan
3. ⏳ **Testing** - Test dengan real backend
4. ⏳ **Deployment** - Deploy ke Vercel/Netlify

---

## Tips untuk Frontend Developer

### React Component Structure
- Semua components functional (dengan hooks)
- Props dengan TypeScript interfaces
- State management di `App.tsx` (parent)
- Child components receive props dan callbacks

### TypeScript
- Semua types defined di `src/types/index.ts`
- Use interfaces untuk props
- Avoid `any` type
- Type semua function parameters dan returns

### Styling
- Tailwind utility classes
- Responsive dengan `md:` prefix
- Custom colors di `tailwind.config.js`
- Global styles di `index.css` (minimal)

### API Calls
- Semua API calls di `services/api.ts`
- Database operations di `services/supabaseService.ts`
- Error handling dengan try-catch
- Loading states untuk UX

---

## Questions?

Jika ada masalah atau pertanyaan:

1. Check dokumentasi ini dulu
2. Check browser console (F12) untuk errors
3. Check Supabase logs (Dashboard → Logs)
4. Tanya di group chat tim

---

**Setup date:** 2026-12-14  
**Last updated:** 2026-12-14  
**Status:** ✅ Ready for development
