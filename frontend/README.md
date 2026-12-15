# NutriO Frontend (Next.js)

AI-powered food recognition and nutrition analysis frontend built with Next.js 15, TypeScript, and Tailwind CSS.

## Features

- 🏠 **Landing Page** - Modern hero section with features
- 📸 **Food Scanning** - Upload food photos for analysis
- 📊 **Results Display** - Detailed nutrition breakdown
- 📝 **Meal History** - Track and review past meals
- 💾 **Local Storage** - Persist data in browser
- 🎨 **Modern UI** - Tailwind CSS with custom design system

## Tech Stack

- **Framework**: Next.js 15 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Animations**: Framer Motion
- **Icons**: Lucide React
- **HTTP Client**: Axios

## Getting Started

### Prerequisites

- Node.js 18+ 
- Backend server running on `http://localhost:8000`

### Installation

```bash
npm install
```

### Development

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000)

### Build

```bash
npm run build
npm start
```

## Project Structure

```
frontend/
├── app/                    # Next.js app directory
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Home page
│   ├── globals.css        # Global styles
│   ├── scan/              # Scan page
│   ├── results/           # Results page
│   └── history/           # History page
├── components/            # React components
├── lib/                   # Utilities & API
│   ├── api.ts            # Backend API calls
│   └── utils.ts          # Helper functions
├── types/                # TypeScript types
│   └── index.ts
└── public/               # Static assets
```

## API Integration

Backend API endpoint configured in `.env.local`:

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### API Endpoints Used

- `POST /api/predict` - Analyze food image
- `POST /api/calibrate` - Calibrate portion size
- `GET /api/nutrition/:id` - Get nutrition data

## Features Details

### Food Scanning
- Drag & drop or click to upload
- Image preview before analysis
- File validation (type, size)
- Loading states

### Results Display
- Food name & confidence score
- Alternative predictions
- Nutrition per portion & per 100g
- Save to history
- New scan action

### Meal History
- List all scanned meals
- Daily totals (last 24h)
- Nutrition breakdown per meal
- Delete individual meals
- Clear all history

## Development

### Adding New Pages

Create new directory in `app/`:

```typescript
// app/new-page/page.tsx
export default function NewPage() {
  return <div>New Page</div>
}
```

### API Calls

Use the API client from `lib/api.ts`:

```typescript
import { predictFood } from '@/lib/api'

const result = await predictFood(imageFile)
```

## Migration from React CRA

This frontend was migrated from Create React App to Next.js 15:

- ✅ Converted to App Router structure
- ✅ Updated imports to use `@/` alias
- ✅ Migrated to `'use client'` components
- ✅ Simplified state management (removed unnecessary complexity)
- ✅ Improved routing with Next.js navigation
- ✅ Updated styling to Tailwind CSS

## License

MIT
