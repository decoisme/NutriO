# NutriScan Frontend

React + TypeScript frontend for NutriScan - AI-Powered Nutritional Scanner.

## Tech Stack

- **Framework:** React 18 with TypeScript
- **Styling:** Tailwind CSS
- **Database:** Supabase (PostgreSQL)
- **HTTP Client:** Axios
- **Build Tool:** Create React App

## Features

- 📸 Image upload with drag-and-drop
- 🤖 Food recognition using AI model (mock data for development)
- 📊 Nutritional information display
- 📏 Calibration panel for portion size adjustment
- 💾 Meal history with Supabase storage
- 📱 Responsive design (mobile-friendly)

## Setup Instructions

### 1. Prerequisites

- Node.js 16+ and npm/yarn
- Supabase account (free tier works)

### 2. Install Dependencies

```powershell
cd frontend
npm install
```

### 3. Configure Supabase

1. Create a new project at https://supabase.com
2. Go to Project Settings → API
3. Copy your project URL and anon/public key
4. Create `.env` file:

```bash
cp .env.example .env
```

5. Edit `.env` and add your Supabase credentials:

```
REACT_APP_SUPABASE_URL=https://your-project.supabase.co
REACT_APP_SUPABASE_ANON_KEY=your-anon-key-here
REACT_APP_API_URL=http://localhost:8000
REACT_APP_USE_MOCK_DATA=true
```

### 4. Set Up Database

Run the SQL schema in Supabase SQL Editor:

See `../docs/database/supabase-schema.sql` for the complete schema.

Or execute from SQL Editor:
1. Go to Supabase Dashboard → SQL Editor
2. Paste the schema from the file
3. Run the query

### 5. Run Development Server

```powershell
npm start
```

App will open at http://localhost:3000

## Development Mode

The app uses mock data by default (`REACT_APP_USE_MOCK_DATA=true`).

This allows frontend development without backend/ML model being ready.

**Mock Features:**
- Random food predictions (Pizza, Burger, Salad, Rice)
- Simulated API delays (2s for prediction, 1s for calibration)
- All nutrition calculations work with mock data

**To Connect Real Backend:**
1. Set `REACT_APP_USE_MOCK_DATA=false` in `.env`
2. Set `REACT_APP_API_URL` to your backend URL
3. Ensure backend is running and accessible

## Project Structure

```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── components/        # React components
│   │   ├── Header.tsx
│   │   ├── UploadScreen.tsx
│   │   ├── ResultsScreen.tsx
│   │   ├── CalibrationPanel.tsx
│   │   └── MealHistory.tsx
│   ├── lib/
│   │   └── supabase.ts    # Supabase client
│   ├── services/
│   │   ├── api.ts         # Backend API calls
│   │   └── supabaseService.ts  # Database operations
│   ├── types/
│   │   └── index.ts       # TypeScript types
│   ├── utils/
│   │   ├── nutrition.ts   # Nutrition calculations
│   │   └── format.ts      # Date/time formatting
│   ├── App.tsx            # Main application
│   ├── index.tsx          # Entry point
│   └── index.css          # Global styles
├── .env.example
├── package.json
├── tsconfig.json
└── tailwind.config.js
```

## Available Scripts

### `npm start`
Runs the app in development mode.  
Open http://localhost:3000 to view it in the browser.

### `npm run build`
Builds the app for production to the `build` folder.  
Optimized and minified for best performance.

### `npm test`
Launches the test runner in interactive watch mode.

## Features Walkthrough

### 1. Upload Screen
- Drag & drop or click to upload
- Image preview before analysis
- File validation (type, size)
- Loading state during prediction

### 2. Results Screen
- Food name with confidence score
- Alternative predictions
- Nutritional breakdown (calories, protein, carbs, fat)
- Per 100g reference values
- Action buttons (calibrate, save, new scan)

### 3. Calibration Panel
- 5 calibration methods:
  - 🪙 Coin (diameter)
  - 💳 Credit Card (standard size)
  - ✋ Hand (width)
  - 🍽️ Plate (diameter)
  - ⚖️ Manual (exact weight)
- Real-time portion adjustment
- Updates nutrition values automatically

### 4. Meal History
- Today's summary (total macros)
- Expandable meal cards
- Delete functionality
- Timestamps and portion info
- Calibration indicators

## TypeScript Types

All types are defined in `src/types/index.ts`:

- `NutritionData` - Macro information
- `FoodPrediction` - AI prediction result
- `PredictionResult` - Complete prediction response
- `CalibrationData` - Calibration input
- `Meal` - Meal database record
- `ViewType` - Navigation state

## Styling

Using Tailwind CSS with custom configuration:

- Primary color: Green (`#10b981`)
- Font: Inter
- Responsive breakpoints
- Custom utilities for gradients

## Integration Points

### Backend API (when ready)

**POST /api/predict**
- Input: FormData with image file
- Output: PredictionResult

**POST /api/calibrate**
- Input: CalibrationData
- Output: Calibrated portion & nutrition

### Supabase Database

**Tables:**
- `meals` - User meal history

**Operations:**
- `saveMeal()` - Insert new meal
- `getMeals()` - Fetch meal history
- `deleteMeal()` - Remove meal

## Troubleshooting

### Module not found errors
```powershell
rm -rf node_modules package-lock.json
npm install
```

### Supabase connection issues
- Verify URL and key in `.env`
- Check Supabase project is active
- Run database schema if not done

### Mock data not working
- Check `REACT_APP_USE_MOCK_DATA=true` in `.env`
- Restart development server after `.env` changes

### Tailwind styles not applying
```powershell
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

## Deployment

### Build for Production

```powershell
npm run build
```

### Deploy Options

**Vercel (Recommended):**
```powershell
npm install -g vercel
vercel
```

**Netlify:**
```powershell
npm install -g netlify-cli
netlify deploy --prod
```

**Manual:**
Upload `build/` folder to any static hosting (S3, GitHub Pages, etc.)

### Environment Variables for Production

Don't forget to set environment variables in your hosting platform:
- `REACT_APP_SUPABASE_URL`
- `REACT_APP_SUPABASE_ANON_KEY`
- `REACT_APP_API_URL`
- `REACT_APP_USE_MOCK_DATA=false` (for production with real backend)

## Contributing

This is an academic project for COSC6051001 - Deep Learning.

Team members should:
1. Create feature branches (`feature/component-name`)
2. Test thoroughly before PR
3. Update this README if adding features
4. Document AI tool usage in `../docs/ai-usage-log.md`

## License

Academic project - BINUS University 2026
