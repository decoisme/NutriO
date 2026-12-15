'use client'

import { useEffect, useState } from 'react'
import Link from 'next/link'
import { ArrowLeft, Scan, Trash2, Calendar, TrendingUp } from 'lucide-react'
import { Meal } from '@/types'
import { formatDate } from '@/lib/utils'

export default function HistoryPage() {
  const [meals, setMeals] = useState<Meal[]>([])
  const [stats, setStats] = useState({
    totalCalories: 0,
    totalProtein: 0,
    totalCarbs: 0,
    totalFat: 0,
  })

  useEffect(() => {
    loadHistory()
  }, [])

  const loadHistory = () => {
    const data = localStorage.getItem('mealHistory')
    if (data) {
      const history = JSON.parse(data)
      setMeals(history)
      
      // Calculate daily stats (last 24 hours)
      const yesterday = new Date(Date.now() - 24 * 60 * 60 * 1000)
      const todayMeals = history.filter((meal: Meal) => 
        new Date(meal.timestamp) > yesterday
      )
      
      const totals = todayMeals.reduce((acc: any, meal: Meal) => ({
        totalCalories: acc.totalCalories + meal.nutrition.calories,
        totalProtein: acc.totalProtein + meal.nutrition.protein,
        totalCarbs: acc.totalCarbs + meal.nutrition.carbs,
        totalFat: acc.totalFat + meal.nutrition.fat,
      }), { totalCalories: 0, totalProtein: 0, totalCarbs: 0, totalFat: 0 })
      
      setStats(totals)
    }
  }

  const handleDelete = (mealId: string) => {
    if (!confirm('Delete this meal from history?')) return

    const updated = meals.filter(m => m.id !== mealId)
    setMeals(updated)
    localStorage.setItem('mealHistory', JSON.stringify(updated))
    loadHistory()
  }

  const handleClearAll = () => {
    if (!confirm('Delete all meal history? This cannot be undone.')) return
    
    localStorage.removeItem('mealHistory')
    setMeals([])
    setStats({
      totalCalories: 0,
      totalProtein: 0,
      totalCarbs: 0,
      totalFat: 0,
    })
  }

  return (
    <div className="min-h-screen bg-canvas">
      {/* Header */}
      <header className="border-b border-white/10 backdrop-blur-md">
        <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <Link 
                href="/"
                className="inline-flex items-center gap-2 text-sm text-muted hover:text-ink"
              >
                <ArrowLeft size={18} />
                Back
              </Link>
              <h1 className="text-2xl font-bold">Meal History</h1>
            </div>
            {meals.length > 0 && (
              <button
                onClick={handleClearAll}
                className="text-sm text-danger hover:text-danger/90"
              >
                Clear All
              </button>
            )}
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-5xl px-4 py-12 sm:px-6 lg:px-8">
        {meals.length === 0 ? (
          <div className="text-center py-20">
            <div className="inline-flex rounded-2xl bg-white/5 p-6">
              <Calendar size={48} className="text-muted" />
            </div>
            <h2 className="mt-6 text-2xl font-bold">No Meals Yet</h2>
            <p className="mt-2 text-muted">
              Start scanning your food to build your meal history
            </p>
            <Link
              href="/scan"
              className="mt-6 inline-flex items-center gap-2 rounded-full bg-botanical px-8 py-4 font-semibold text-canvas transition-all hover:bg-botanical/90"
            >
              <Scan size={20} />
              Scan Your First Meal
            </Link>
          </div>
        ) : (
          <div className="space-y-6">
            {/* Daily Stats */}
            <div className="rounded-3xl border border-white/10 bg-white/[0.02] p-6 backdrop-blur-md">
              <div className="flex items-center gap-2 text-botanical">
                <TrendingUp size={20} />
                <h2 className="font-semibold">Today's Totals (Last 24h)</h2>
              </div>
              <div className="mt-4 grid grid-cols-2 gap-4 sm:grid-cols-4">
                <StatCard
                  label="Calories"
                  value={Math.round(stats.totalCalories)}
                  unit="kcal"
                />
                <StatCard
                  label="Protein"
                  value={Math.round(stats.totalProtein * 10) / 10}
                  unit="g"
                />
                <StatCard
                  label="Carbs"
                  value={Math.round(stats.totalCarbs * 10) / 10}
                  unit="g"
                />
                <StatCard
                  label="Fat"
                  value={Math.round(stats.totalFat * 10) / 10}
                  unit="g"
                />
              </div>
            </div>

            {/* Meal List */}
            <div className="space-y-4">
              <h2 className="text-lg font-semibold">All Meals ({meals.length})</h2>
              {meals.map((meal) => (
                <MealCard
                  key={meal.id}
                  meal={meal}
                  onDelete={() => handleDelete(meal.id)}
                />
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  )
}

function StatCard({ label, value, unit }: { label: string; value: number; unit: string }) {
  return (
    <div className="rounded-xl border border-white/10 bg-white/[0.02] p-4 text-center">
      <p className="text-xs font-semibold uppercase tracking-wide text-muted">
        {label}
      </p>
      <p className="mt-2 text-2xl font-bold">
        {value}
        <span className="ml-1 text-sm text-muted">{unit}</span>
      </p>
    </div>
  )
}

function MealCard({ meal, onDelete }: { meal: Meal; onDelete: () => void }) {
  return (
    <div className="rounded-2xl border border-white/10 bg-white/[0.02] p-6 backdrop-blur-md transition-all hover:border-white/20">
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <div className="flex items-center gap-3">
            <h3 className="text-xl font-bold">{meal.food_name}</h3>
            <span className="rounded-full bg-botanical/10 px-3 py-1 text-xs font-semibold text-botanical">
              {meal.portion_g}g
            </span>
          </div>
          <p className="mt-1 text-sm text-muted">
            {formatDate(meal.timestamp)}
          </p>

          {/* Nutrition Grid */}
          <div className="mt-4 grid grid-cols-4 gap-4 text-center text-sm">
            <div>
              <p className="text-muted">Calories</p>
              <p className="mt-1 font-semibold">{meal.nutrition.calories} kcal</p>
            </div>
            <div>
              <p className="text-muted">Protein</p>
              <p className="mt-1 font-semibold">{meal.nutrition.protein}g</p>
            </div>
            <div>
              <p className="text-muted">Carbs</p>
              <p className="mt-1 font-semibold">{meal.nutrition.carbs}g</p>
            </div>
            <div>
              <p className="text-muted">Fat</p>
              <p className="mt-1 font-semibold">{meal.nutrition.fat}g</p>
            </div>
          </div>
        </div>

        <button
          onClick={onDelete}
          className="ml-4 rounded-lg p-2 text-muted transition-colors hover:bg-danger/10 hover:text-danger"
        >
          <Trash2 size={18} />
        </button>
      </div>
    </div>
  )
}
