import React, { useState } from 'react';
import { Clock3, Leaf, ScanLine, Trash2 } from 'lucide-react';
import { Meal } from '../types';
import { formatDate, formatTime } from '../utils/format';

interface MealHistoryProps {
  meals: Meal[];
  onDeleteMeal: (mealId: string) => void;
  onNewScan: () => void;
}

const MealHistory: React.FC<MealHistoryProps> = ({ meals, onDeleteMeal, onNewScan }) => {
  const [expandedMeal, setExpandedMeal] = useState<string | null>(null);
  const totals = meals.reduce((sum, meal) => ({
    calories: sum.calories + meal.nutrition.calories,
    protein: sum.protein + meal.nutrition.protein,
    carbs: sum.carbs + meal.nutrition.carbs,
    fat: sum.fat + meal.nutrition.fat
  }), { calories: 0, protein: 0, carbs: 0, fat: 0 });

  if (meals.length === 0) {
    return (
      <section className="py-12 sm:py-20">
        <p className="editorial-kicker">Food journal · Archive</p>
        <div className="mt-8 max-w-2xl rounded-[1.5rem] border border-white/10 bg-white/[0.025] px-6 py-12 sm:px-10 sm:py-16">
          <Leaf aria-hidden="true" size={25} strokeWidth={1.4} className="text-muted" />
          <h1 className="editorial-title mt-6 text-4xl sm:text-5xl">Your journal starts here.</h1>
          <p className="mt-4 max-w-md text-sm leading-6 text-muted">
            Saved meals will gather here, along with their estimated nutrition details.
          </p>
          <button type="button" onClick={onNewScan} className="mt-8 inline-flex min-h-12 items-center gap-2 rounded-full bg-[#F4F4F5] px-6 text-sm font-semibold text-[#09090B] transition-colors hover:bg-[#D4D4D8]">
            <ScanLine aria-hidden="true" size={17} /> Scan a meal
          </button>
        </div>
      </section>
    );
  }

  return (
    <section className="py-4 sm:py-8">
      <div className="flex flex-col gap-6 border-b border-line pb-8 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <p className="editorial-kicker">Food journal · Archive</p>
          <h1 className="editorial-title mt-3 text-4xl sm:text-5xl">Meals, remembered.</h1>
          <p className="mt-3 text-sm text-muted">{meals.length} saved {meals.length === 1 ? 'entry' : 'entries'}</p>
        </div>
        <button type="button" onClick={onNewScan} className="inline-flex min-h-11 items-center justify-center gap-2 self-start rounded-full border border-white/10 bg-white/[0.025] px-5 text-sm font-medium text-ink transition-colors hover:bg-sage/50 sm:self-auto">
          <ScanLine aria-hidden="true" size={16} /> New scan
        </button>
      </div>

      <div className="grid gap-8 py-8 lg:grid-cols-[minmax(0,1fr)_17rem] lg:gap-14">
        <div>
          <div className="mb-4 flex items-center justify-between">
            <h2 className="text-sm font-semibold tracking-wide">Recent entries</h2>
            <span className="editorial-kicker">Newest first</span>
          </div>
          <div className="divide-y divide-white/[0.08] rounded-[1.5rem] border border-white/10 bg-white/[0.02] px-4 sm:px-5">
            {meals.map((meal) => {
              const isExpanded = expandedMeal === meal.id;
              const detailsId = `meal-details-${meal.id}`;
              return (
                <article key={meal.id} className="py-4 transition-colors hover:bg-white/[0.02] sm:py-5">
                  <div className="grid grid-cols-[3.5rem_minmax(0,1fr)_auto] items-center gap-4 sm:grid-cols-[4.5rem_minmax(0,1fr)_auto_auto] sm:gap-5">
                    <div aria-hidden="true" className="flex aspect-square items-center justify-center rounded-xl border border-white/10 bg-white/[0.04] text-muted">
                      <Leaf size={20} strokeWidth={1.4} />
                    </div>
                    <button
                      type="button"
                      aria-expanded={isExpanded}
                      aria-controls={detailsId}
                      onClick={() => setExpandedMeal(isExpanded ? null : meal.id)}
                      className="min-w-0 text-left"
                    >
                      <span className="block truncate text-base font-semibold tracking-tight text-ink">{meal.food_name}</span>
                      <span className="mt-1 flex flex-wrap items-center gap-x-2 gap-y-1 text-xs text-muted">
                        <span className="inline-flex items-center gap-1"><Clock3 aria-hidden="true" size={13} />{formatTime(meal.timestamp)}</span>
                        <span aria-hidden="true">·</span>
                        <span>{formatDate(meal.timestamp)}</span>
                        <span aria-hidden="true">·</span>
                        <span>{meal.portion_g} g</span>
                      </span>
                    </button>
                    <div className="text-right">
                      <p className="tabular-nums text-lg font-semibold leading-none">{meal.nutrition.calories}</p>
                      <p className="mt-1 text-[0.65rem] uppercase tracking-wider text-muted">kcal</p>
                    </div>
                    <button
                      type="button"
                      onClick={() => onDeleteMeal(meal.id)}
                      aria-label={`Delete ${meal.food_name} from history`}
                      className="hidden h-10 w-10 items-center justify-center text-muted transition-colors hover:bg-[#27272A] hover:text-danger sm:inline-flex"
                    >
                      <Trash2 aria-hidden="true" size={16} strokeWidth={1.7} />
                    </button>
                  </div>
                  {isExpanded && (
                    <div id={detailsId} className="ml-[4.5rem] mt-5 border-t border-line pt-4 sm:ml-[6.5rem]">
                      <div className="grid grid-cols-3 gap-4 text-sm">
                        <div><p className="text-xs text-muted">Protein</p><p className="mt-1 tabular-nums font-semibold">{meal.nutrition.protein} g</p></div>
                        <div><p className="text-xs text-muted">Carbohydrate</p><p className="mt-1 tabular-nums font-semibold">{meal.nutrition.carbs} g</p></div>
                        <div><p className="text-xs text-muted">Fat</p><p className="mt-1 tabular-nums font-semibold">{meal.nutrition.fat} g</p></div>
                      </div>
                      <div className="mt-4 flex flex-wrap gap-x-5 gap-y-1 text-xs text-muted">
                        <span>Model confidence: {Math.round(meal.confidence * 100)}%</span>
                        {meal.is_calibrated && <span>Portion adjusted</span>}
                        {meal.calibration_method && <span>Method: {meal.calibration_method.replace('_', ' ')}</span>}
                      </div>
                      <button type="button" onClick={() => onDeleteMeal(meal.id)} className="mt-4 inline-flex min-h-10 items-center gap-2 text-xs font-medium text-danger sm:hidden">
                        <Trash2 aria-hidden="true" size={14} /> Delete entry
                      </button>
                    </div>
                  )}

                </article>
              );
            })}
          </div>
        </div>

        <aside className="h-fit rounded-[1.5rem] border border-white/10 bg-white/[0.025] p-5 sm:p-6">
          <p className="editorial-kicker">Journal totals</p>
          <h2 className="editorial-title mt-3 text-2xl">Across saved entries</h2>
          <p className="mt-2 text-xs leading-5 text-muted">Combined values for all meals currently shown, not a daily target.</p>
          <dl className="mt-6 divide-y divide-line border-y border-line">
            <div className="flex items-baseline justify-between py-3"><dt className="text-sm text-muted">Energy</dt><dd className="tabular-nums font-semibold">{totals.calories} <span className="text-xs font-normal text-muted">kcal</span></dd></div>
            <div className="flex items-baseline justify-between py-3"><dt className="text-sm text-muted">Protein</dt><dd className="tabular-nums font-semibold">{totals.protein.toFixed(1)} <span className="text-xs font-normal text-muted">g</span></dd></div>
            <div className="flex items-baseline justify-between py-3"><dt className="text-sm text-muted">Carbohydrate</dt><dd className="tabular-nums font-semibold">{totals.carbs.toFixed(1)} <span className="text-xs font-normal text-muted">g</span></dd></div>
            <div className="flex items-baseline justify-between py-3"><dt className="text-sm text-muted">Fat</dt><dd className="tabular-nums font-semibold">{totals.fat.toFixed(1)} <span className="text-xs font-normal text-muted">g</span></dd></div>
          </dl>
          <p className="mt-4 text-xs leading-5 text-muted">Nutrition values are estimates and may vary with ingredients and preparation.</p>
        </aside>
      </div>
    </section>
  );
};

export default MealHistory;
