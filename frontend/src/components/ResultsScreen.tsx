import React from 'react';
import { ArrowLeft, BookmarkPlus, ChevronDown, CircleHelp, Ruler, ScanLine } from 'lucide-react';
import { PredictionResult } from '../types';
import { calculateTotalNutrition } from '../utils/nutrition';

interface ResultsScreenProps {
  data: PredictionResult;
  onCalibrate: () => void;
  onSaveMeal: () => void;
  onNewScan: () => void;
  loading: boolean;
}

const ResultsScreen: React.FC<ResultsScreenProps> = ({ data, onCalibrate, onSaveMeal, onNewScan, loading }) => {
  const totalNutrition = calculateTotalNutrition(data.nutrition_per_100g, data.estimated_portion_g);
  const confidencePercent = Math.round(data.prediction.confidence * 100);
  const macros = [
    { label: 'Protein', value: totalNutrition.protein },
    { label: 'Carbs', value: totalNutrition.carbs },
    { label: 'Fat', value: totalNutrition.fat }
  ];
  const largestMacro = Math.max(...macros.map(({ value }) => value), 1);

  return (
    <section className="mx-auto max-w-content py-4 sm:py-8">
      <div className="mb-7 flex flex-wrap items-end justify-between gap-4">
        <div>
          <p className="text-xs font-semibold uppercase tracking-[0.14em] text-muted">Your scan</p>
          <h1 className="mt-2 text-3xl font-semibold tracking-[-0.04em] sm:text-4xl">Nutrition overview</h1>
        </div>
        <button type="button" onClick={onNewScan} disabled={loading} className="inline-flex min-h-10 items-center gap-2 rounded-lg px-2 text-sm font-medium text-muted transition-colors hover:text-ink disabled:opacity-50">
          <ArrowLeft aria-hidden="true" size={16} /> New scan
        </button>
      </div>

      <div className="grid gap-6 lg:grid-cols-[minmax(0,1.05fr)_minmax(20rem,0.95fr)] lg:gap-8">
        <div className="min-w-0">
          <div className="overflow-hidden rounded-[1.5rem] border border-white/10 bg-white/[0.025]">
            {data.image_preview ? (
              <img src={data.image_preview} alt={`Scanned meal: ${data.prediction.food_name}`} className="image-reveal aspect-[4/3] w-full object-cover" />
            ) : (
              <div className="aspect-[4/3] w-full bg-sage/50" />
            )}
          </div>
          <div className="mt-4 flex flex-wrap items-center justify-between gap-2 text-xs text-muted">
            <span>Identified from your image</span>
            <span>Model confidence: <strong className="font-semibold text-ink">{confidencePercent}%</strong></span>
          </div>
          {data.prediction.alternatives && data.prediction.alternatives.length > 0 && (
            <details className="group mt-5 border-t border-line pt-4">
              <summary className="flex min-h-10 cursor-pointer list-none items-center justify-between gap-4 text-sm font-medium text-ink">
                Other possible matches
                <ChevronDown aria-hidden="true" size={16} className="text-muted transition-transform group-open:rotate-180" />
              </summary>
              <ul className="mt-2 divide-y divide-line">
                {data.prediction.alternatives.map((alternative) => (
                  <li key={alternative.food_name} className="flex justify-between py-2.5 text-sm">
                    <span>{alternative.food_name}</span>
                    <span className="tabular-nums text-muted">{Math.round(alternative.confidence * 100)}%</span>
                  </li>
                ))}
              </ul>
            </details>
          )}
        </div>

        <div className="rounded-[1.5rem] border border-white/10 bg-white/[0.035] p-5 shadow-subtle backdrop-blur-md sm:p-7">
          <div className="border-b border-line pb-5">
            <p className="text-xs font-semibold uppercase tracking-[0.12em] text-muted">Identified food</p>
            <h2 className="mt-2 break-words text-2xl font-semibold tracking-tight sm:text-3xl">{data.prediction.food_name}</h2>
          </div>

          <div className="flex items-center justify-between gap-4 border-b border-line py-4">
            <div>
              <p className="text-sm font-medium">Estimated serving</p>
              <p className="mt-1 text-xs text-muted">Adjust if you know the portion</p>
            </div>
            <div className="flex items-center gap-3">
              <p className="tabular-nums text-lg font-semibold">{data.estimated_portion_g}<span className="ml-1 text-sm font-normal text-muted">g</span></p>
              <button type="button" onClick={onCalibrate} disabled={loading} aria-label={data.is_calibrated ? 'Adjust portion again' : 'Adjust portion'} className="inline-flex h-10 w-10 items-center justify-center rounded-lg border border-line text-botanical transition-colors hover:bg-sage/50 disabled:opacity-50">
                <Ruler aria-hidden="true" size={17} />
              </button>
            </div>
          </div>

          <div className="py-5">
            <p className="text-xs font-semibold uppercase tracking-[0.12em] text-muted">Estimated nutrition · this serving</p>
            <div className="mt-3 flex items-end gap-2">
              <span className="tabular-nums text-6xl font-semibold leading-none tracking-[-0.06em] text-ink">{totalNutrition.calories}</span>
              <span className="pb-1 text-sm text-muted">kcal</span>
            </div>
            <div className="mt-6 space-y-4">
              {macros.map((macro) => (
                <div key={macro.label}>
                  <div className="mb-2 flex items-center justify-between text-sm">
                    <span className="text-muted">{macro.label}</span>
                    <span className="tabular-nums font-semibold">{macro.value}<span className="ml-1 text-xs font-normal text-muted">g</span></span>
                  </div>
                  <div className="h-1.5 overflow-hidden rounded-full bg-raised" role="img" aria-label={`${macro.label}: ${macro.value} grams`}>
                    <div className="h-full rounded-full bg-[#D4D4D8] transition-all duration-300" style={{ width: `${Math.max(3, (macro.value / largestMacro) * 100)}%` }} />
                  </div>
                </div>
              ))}
            </div>
          </div>

          <details className="group border-t border-line py-3">
            <summary className="flex min-h-10 cursor-pointer list-none items-center justify-between text-sm font-medium">
              Nutrition per 100 g
              <ChevronDown aria-hidden="true" size={16} className="text-muted transition-transform group-open:rotate-180" />
            </summary>
            <dl className="grid grid-cols-2 gap-x-4 gap-y-3 pb-2 pt-2 text-sm sm:grid-cols-4">
              <div><dt className="text-xs text-muted">Calories</dt><dd className="mt-1 tabular-nums font-medium">{data.nutrition_per_100g.calories} kcal</dd></div>
              <div><dt className="text-xs text-muted">Protein</dt><dd className="mt-1 tabular-nums font-medium">{data.nutrition_per_100g.protein} g</dd></div>
              <div><dt className="text-xs text-muted">Carbs</dt><dd className="mt-1 tabular-nums font-medium">{data.nutrition_per_100g.carbs} g</dd></div>
              <div><dt className="text-xs text-muted">Fat</dt><dd className="mt-1 tabular-nums font-medium">{data.nutrition_per_100g.fat} g</dd></div>
            </dl>
          </details>

          <div className="mt-3 grid gap-2 sm:grid-cols-2">
            <button type="button" onClick={onSaveMeal} disabled={loading} className="inline-flex min-h-12 items-center justify-center gap-2 rounded-full bg-[#F4F4F5] px-4 text-sm font-semibold text-[#09090B] transition-colors hover:bg-[#D4D4D8] disabled:cursor-not-allowed disabled:opacity-50">
              <BookmarkPlus aria-hidden="true" size={17} /> Save to history
            </button>
            <button type="button" onClick={onNewScan} disabled={loading} className="inline-flex min-h-12 items-center justify-center gap-2 rounded-full border border-white/10 bg-white/[0.025] px-4 text-sm font-medium transition-colors hover:bg-raised disabled:opacity-50">
              <ScanLine aria-hidden="true" size={17} /> Scan another
            </button>
          </div>
          <p className="mt-4 flex gap-2 text-xs leading-5 text-muted">
            <CircleHelp aria-hidden="true" size={15} className="mt-0.5 shrink-0" />
            Estimates can vary by recipe, ingredients, and portion. Not medical advice.
          </p>
        </div>
      </div>
    </section>
  );
};

export default ResultsScreen;
