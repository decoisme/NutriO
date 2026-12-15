'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'
import { ArrowLeft, Scan, Save, CheckCircle2, Flame, Beef, Wheat, Droplet } from 'lucide-react'
import { PredictionResult } from '@/types'
import { calculateTotalNutrition } from '@/lib/utils'

export default function ResultsPage() {
  const router = useRouter()
  const [result, setResult] = useState<PredictionResult | null>(null)
  const [saved, setSaved] = useState(false)

  useEffect(() => {
    const data = sessionStorage.getItem('predictionResult')
    if (!data) {
      router.push('/scan')
      return
    }
    setResult(JSON.parse(data))
  }, [router])

  const handleSave = () => {
    if (!result) return

    // Get existing history
    const historyData = localStorage.getItem('mealHistory')
    const history = historyData ? JSON.parse(historyData) : []

    // Add new meal
    const totalNutrition = calculateTotalNutrition(
      result.nutrition_per_100g,
      result.estimated_portion_g
    )

    const meal = {
      id: Date.now().toString(),
      food_name: result.prediction.food_name,
      food_id: result.prediction.food_id,
      portion_g: result.estimated_portion_g,
      nutrition: totalNutrition,
      confidence: result.prediction.confidence,
      is_calibrated: result.is_calibrated || false,
      calibration_method: result.calibration_method,
      timestamp: new Date().toISOString()
    }

    history.unshift(meal)
    localStorage.setItem('mealHistory', JSON.stringify(history))
    
    setSaved(true)
    setTimeout(() => setSaved(false), 2000)
  }

  if (!result) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-canvas">
        <div className="text-center">
          <p className="text-muted">Loading...</p>
        </div>
      </div>
    )
  }

  const totalNutrition = calculateTotalNutrition(
    result.nutrition_per_100g,
    result.estimated_portion_g
  )

  return (
    <div className="min-h-screen bg-canvas">
      {/* Header */}
      <header className="border-b border-white/10 backdrop-blur-md">
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Link 
                href="/scan"
                className="inline-flex items-center gap-2 text-sm text-muted hover:text-ink"
              >
                <ArrowLeft size={18} />
                Back
              </Link>
              <h1 className="text-2xl font-bold">Analysis Results</h1>
            </div>
            <Link
              href="/history"
              className="text-sm text-botanical hover:text-botanical/90"
            >
              View History
            </Link>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-5xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="space-y-6">
          {/* Food Image & Name */}
          <div className="overflow-hidden rounded-3xl border border-white/10 bg-white/[0.02] backdrop-blur-md">
            {result.image_preview && (
              <img
                src={result.image_preview}
                alt={result.prediction.food_name}
                className="h-64 w-full object-cover"
              />
            )}
            <div className="p-6">
              <div className="flex items-start justify-between">
                <div>
                  <h2 className="text-3xl font-bold">{result.prediction.food_name}</h2>
                  <p className="mt-2 text-sm text-muted">
                    Confidence: {Math.round(result.prediction.confidence * 100)}%
                  </p>
                  <p className="mt-1 text-sm text-botanical">
                    Estimated portion: {result.estimated_portion_g}g
                  </p>
                </div>
              </div>

              {/* Alternatives */}
              {result.prediction.alternatives && result.prediction.alternatives.length > 0 && (
                <div className="mt-4 rounded-xl border border-white/10 bg-white/[0.02] p-4">
                  <p className="text-xs font-semibold uppercase tracking-wide text-muted">
                    Other possibilities
                  </p>
                  <div className="mt-2 flex flex-wrap gap-2">
                    {result.prediction.alternatives.slice(0, 3).map((alt, idx) => (
                      <span
                        key={idx}
                        className="rounded-full bg-white/5 px-3 py-1 text-xs"
                      >
                        {alt.food_name} ({Math.round(alt.confidence * 100)}%)
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Nutrition Cards */}
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <NutritionCard
              icon={<Flame size={24} />}
              label="Calories"
              value={totalNutrition.calories}
              unit="kcal"
              color="text-orange-500"
            />
            <NutritionCard
              icon={<Beef size={24} />}
              label="Protein"
              value={totalNutrition.protein}
              unit="g"
              color="text-red-500"
            />
            <NutritionCard
              icon={<Wheat size={24} />}
              label="Carbs"
              value={totalNutrition.carbs}
              unit="g"
              color="text-yellow-500"
            />
            <NutritionCard
              icon={<Droplet size={24} />}
              label="Fat"
              value={totalNutrition.fat}
              unit="g"
              color="text-blue-500"
            />
          </div>

          {/* Per 100g Info */}
          <div className="rounded-2xl border border-white/10 bg-white/[0.02] p-6">
            <h3 className="font-semibold">Nutrition per 100g</h3>
            <div className="mt-4 grid grid-cols-4 gap-4 text-center text-sm">
              <div>
                <p className="text-muted">Calories</p>
                <p className="mt-1 font-semibold">{result.nutrition_per_100g.calories} kcal</p>
              </div>
              <div>
                <p className="text-muted">Protein</p>
                <p className="mt-1 font-semibold">{result.nutrition_per_100g.protein}g</p>
              </div>
              <div>
                <p className="text-muted">Carbs</p>
                <p className="mt-1 font-semibold">{result.nutrition_per_100g.carbs}g</p>
              </div>
              <div>
                <p className="text-muted">Fat</p>
                <p className="mt-1 font-semibold">{result.nutrition_per_100g.fat}g</p>
              </div>
            </div>
          </div>

          {/* Action Buttons */}
          <div className="flex gap-4">
            <button
              onClick={handleSave}
              disabled={saved}
              className="flex flex-1 items-center justify-center gap-2 rounded-2xl bg-botanical px-6 py-4 font-semibold text-canvas transition-all hover:bg-botanical/90 disabled:opacity-50"
            >
              {saved ? (
                <>
                  <CheckCircle2 size={20} />
                  Saved!
                </>
              ) : (
                <>
                  <Save size={20} />
                  Save to History
                </>
              )}
            </button>
            <Link
              href="/scan"
              className="flex flex-1 items-center justify-center gap-2 rounded-2xl border border-white/10 bg-white/[0.02] px-6 py-4 font-semibold transition-all hover:bg-white/[0.05]"
            >
              <Scan size={20} />
              New Scan
            </Link>
          </div>
        </div>
      </main>
    </div>
  )
}

function NutritionCard({ 
  icon, 
  label, 
  value, 
  unit, 
  color 
}: { 
  icon: React.ReactNode
  label: string
  value: number
  unit: string
  color: string
}) {
  return (
    <div className="rounded-2xl border border-white/10 bg-white/[0.02] p-6">
      <div className={`inline-flex rounded-xl bg-white/5 p-3 ${color}`}>
        {icon}
      </div>
      <div className="mt-4">
        <p className="text-xs font-semibold uppercase tracking-wide text-muted">
          {label}
        </p>
        <p className="mt-2 text-3xl font-bold">
          {value}
          <span className="ml-1 text-lg text-muted">{unit}</span>
        </p>
      </div>
    </div>
  )
}
