# ⚡ Quick Start - NutriScan Frontend

Langkah tercepat untuk jalankan frontend NutriScan.

## 1️⃣ Install Node.js

**Check apakah sudah ada:**
```powershell
node --version
npm --version
```

**Jika belum ada, download:**
https://nodejs.org/ (pilih LTS version)

## 2️⃣ Setup Supabase (5 menit)

1. Buka https://supabase.com dan sign up
2. Create new project → tunggu ~2 menit
3. Go to **Settings** → **API**
4. Copy **URL** dan **anon public key**

## 3️⃣ Setup Database (2 menit)

1. Di Supabase dashboard → **SQL Editor**
2. Copy semua dari file `docs/database/supabase-schema.sql`
3. Paste dan Run (F5)
4. Lihat pesan sukses

## 4️⃣ Run Frontend (3 menit)

```powershell
# 1. Masuk ke folder frontend
cd frontend

# 2. Install dependencies (pertama kali saja, ~1 menit)
npm install

# 3. Buat file .env
cp .env.example .env

# 4. Edit .env, isi Supabase credentials:
#    REACT_APP_SUPABASE_URL=https://your-project.supabase.co
#    REACT_APP_SUPABASE_ANON_KEY=your-key-here
#    REACT_APP_USE_MOCK_DATA=true

# 5. Jalankan!
npm start
```

Browser akan buka otomatis ke http://localhost:3000

## 5️⃣ Test (1 menit)

1. Upload gambar makanan (drag & drop atau browse)
2. Klik "Analyze" → tunggu ~2 detik
3. Lihat hasil prediksi! (mock data: random Pizza/Burger/Salad/Rice)
4. Try "Calibrate Portion Size"
5. Click "Save to Meal History"
6. Check "History" tab

✅ **Done! Frontend berjalan dengan mock data.**

---

## Troubleshooting

### "npm not found"
Install Node.js dulu: https://nodejs.org/

### "Module not found"
```powershell
cd frontend
rm -rf node_modules
npm install
```

### ".env tidak terbaca"
- Pastikan file name exactly `.env` (bukan `.env.txt`)
- Restart server: Ctrl+C lalu `npm start` lagi

### "Port 3000 already in use"
```powershell
# Kill proses di port 3000
netstat -ano | findstr :3000
taskkill /PID <number> /F
npm start
```

---

## Next Steps

- ✅ **Frontend ready dengan mock data**
- ⏳ **Backend:** Tunggu rekan selesai train ML model
- ⏳ **Integration:** Connect frontend ke backend
- ⏳ **Testing:** Test dengan real food predictions

---

**Setup time:** ~10 menit total  
**Last updated:** 2026-12-14

**Need detailed guide?** → See `frontend/SETUP-GUIDE.md`
