# Setup Instructions - NutriScan Frontend

## Prerequisites
- ✅ Node.js 16+ installed
- ✅ npm or yarn installed
- ✅ Supabase account (already created)

---

## Step-by-Step Setup

### 1️⃣ Install Dependencies

```powershell
cd frontend
npm install
```

This will install:
- react + react-dom
- @supabase/supabase-js (for React)
- typescript
- axios
- tailwindcss

**⏱️ Time:** ~1-2 minutes

---

### 2️⃣ Setup Database Schema

Your Supabase project is ready, but you need to create the `meals` table.

1. Go to: https://supabase.com/dashboard/project/vchqmszhyzaqcehaaoqx
2. Click **SQL Editor** in sidebar
3. Click **New Query**
4. Copy and paste this SQL:

```sql
-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create meals table
CREATE TABLE IF NOT EXISTS public.meals (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    food_name VARCHAR(100) NOT NULL,
    food_id VARCHAR(50) NOT NULL,
    portion_g FLOAT NOT NULL CHECK (portion_g > 0),
    calories FLOAT NOT NULL CHECK (calories >= 0),
    protein FLOAT NOT NULL CHECK (protein >= 0),
    carbs FLOAT NOT NULL CHECK (carbs >= 0),
    fat FLOAT NOT NULL CHECK (fat >= 0),
    confidence FLOAT NOT NULL CHECK (confidence >= 0 AND confidence <= 1),
    is_calibrated BOOLEAN DEFAULT FALSE,
    calibration_method VARCHAR(50),
    timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT TIMEZONE('utc'::text, NOW()) NOT NULL
);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_meals_user_id ON public.meals(user_id);
CREATE INDEX IF NOT EXISTS idx_meals_timestamp ON public.meals(timestamp DESC);

-- Enable Row Level Security
ALTER TABLE public.meals ENABLE ROW LEVEL SECURITY;

-- Allow anonymous inserts (for development)
CREATE POLICY "Allow anonymous inserts" 
ON public.meals FOR INSERT TO anon WITH CHECK (true);

-- Allow anonymous to view all meals
CREATE POLICY "Anonymous can view all meals" 
ON public.meals FOR SELECT TO anon USING (true);

-- Allow anonymous to delete meals
CREATE POLICY "Anonymous can delete meals" 
ON public.meals FOR DELETE TO anon USING (true);

-- Success message
SELECT 'Database schema created successfully!' as message;
```

5. Click **Run** (or press F5)
6. ✅ You should see: "Database schema created successfully!"

**⏱️ Time:** ~1 minute

---

### 3️⃣ Verify .env File

The `.env` file is already created with your credentials:

```bash
REACT_APP_SUPABASE_URL=https://vchqmszhyzaqcehaaoqx.supabase.co
REACT_APP_SUPABASE_ANON_KEY=eyJhbGc...
REACT_APP_API_URL=http://localhost:8000
REACT_APP_USE_MOCK_DATA=true
```

✅ **Already configured!** No action needed.

---

### 4️⃣ Run Development Server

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

Browser will automatically open to **http://localhost:3000**

**⏱️ Time:** ~30 seconds

---

## ✅ Testing the Application

### Test 1: Upload & Predict
1. Drag and drop a food image (or click Browse)
2. Click "Analyze Food & Get Nutrition"
3. Wait ~2 seconds (simulated AI processing)
4. ✅ **Result:** Random prediction (Pizza, Burger, Salad, or Rice)

### Test 2: Calibration Panel
1. After prediction, click "Calibrate Portion Size"
2. Select a method (e.g., Coin)
3. Enter size (e.g., 24mm)
4. Click "Apply Calibration"
5. ✅ **Result:** Portion size updates, nutrition recalculates

### Test 3: Save to Database
1. Click "Save to Meal History"
2. ✅ **Result:** Alert shows "Meal saved to history!"
3. Verify in Supabase:
   - Go to Table Editor → `meals`
   - You should see your meal!

### Test 4: View History
1. Click "History" in navigation
2. ✅ **Result:** See your saved meals
3. Click a meal to expand details
4. Click "Delete Meal" to remove

---

## 🔧 Troubleshooting

### "Module not found" errors
```powershell
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### .env not being read
1. Make sure file is named exactly `.env` (not `.env.txt`)
2. Restart dev server:
   ```powershell
   # Press Ctrl+C to stop
   npm start
   ```

### Supabase connection errors
1. Check `.env` file has correct URL and key
2. Verify Supabase project is active (not paused)
3. Check database schema was created (Step 2)
4. Open browser console (F12) to see detailed errors

### Port 3000 already in use
```powershell
# Find and kill process on port 3000
netstat -ano | findstr :3000
taskkill /PID <number> /F

# Then run again
npm start
```

### Tailwind styles not applying
```powershell
npm install -D tailwindcss postcss autoprefixer
npm start
```

---

## 📂 Project Structure

```
frontend/
├── public/
│   └── index.html          # HTML template
├── src/
│   ├── components/         # React components
│   │   ├── Header.tsx
│   │   ├── UploadScreen.tsx
│   │   ├── ResultsScreen.tsx
│   │   ├── CalibrationPanel.tsx
│   │   └── MealHistory.tsx
│   ├── lib/
│   │   └── supabase.ts     # ✅ Supabase client (React way)
│   ├── services/
│   │   ├── api.ts          # Backend API calls
│   │   └── supabaseService.ts  # Database operations
│   ├── types/
│   │   └── index.ts        # TypeScript types
│   ├── utils/
│   │   ├── nutrition.ts
│   │   └── format.ts
│   ├── App.tsx             # Main app
│   ├── index.tsx           # Entry point
│   └── index.css           # Global styles
├── .env                    # ✅ Environment variables
├── package.json
├── tsconfig.json
└── tailwind.config.js
```

---

## 🎯 Current Status

✅ **Working Features:**
- Image upload with preview
- Food prediction (mock data)
- Calibration panel (5 methods)
- Meal history
- Supabase database integration
- Responsive UI

⏳ **Waiting For:**
- Backend ML model from team member
- Real food predictions

---

## 🔄 Switching to Real Backend

When ML model is ready:

1. Edit `.env`:
   ```bash
   REACT_APP_USE_MOCK_DATA=false
   REACT_APP_API_URL=http://localhost:8000  # or backend URL
   ```

2. Restart server:
   ```powershell
   npm start
   ```

3. ✅ Frontend will automatically connect to real backend!

---

## 📞 Need Help?

1. Check this file first
2. Check browser console (F12) for errors
3. Check `frontend/SETUP-GUIDE.md` for detailed guide
4. Ask in team chat

---

**Last Updated:** 2026-12-14  
**Status:** ✅ Ready to use  
**Setup Time:** ~5 minutes total
