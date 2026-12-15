import React from 'react';
import { ArrowLeft, BookmarkPlus, Ruler, Package, Sparkles } from 'lucide-react';
import { PredictionResult } from '../types';
import { calculateTotalNutrition } from '../utils/nutrition';

interface UnifiedResultsScreenProps {
  data: PredictionResult & {
    is_multi_detection?: boolean;
    detections?: Array<{
      food_name: string;
      confidence: number;
      nutrition: any;
      bounding_box?: number[];
    }>;
    total_items?: number;
  };
  onCalibrate: () => void;
  onSaveMeal: () => void;
  onNewScan: () => void;
  loading: boolean;
}

const UnifiedResultsScreen: React.FC<UnifiedResultsScreenProps> = ({ 
  data, 
  onCalibrate, 
  onSaveMeal, 
  onNewScan, 
  loading 
}) => {
  const isMulti = data.is_multi_detection && data.detections && data.detections.length > 1;
  const totalNutrition = calculateTotalNutrition(data.nutrition_per_100g, data.estimated_portion_g);
  
  return (
    <section className="mx-auto max-w-6xl py-4 sm:py-8 px-4">
      {/* Header */}
      <div className="mb-7 flex flex-wrap items-end justify-between gap-4">
        <div>
          <div className="flex items-center gap-2">
            {isMulti && (
              <div className="inline-flex items-center gap-1.5 rounded-full bg-botanical/10 border border-botanical/20 px-3 py-1 text-xs font-medium text-botanical">
                <Package size={12} />
                Multi-Food Detected
              </div>
            )}
          </div>
          <h1 className="mt-2 text-3xl font-semibold tracking-[-0.04em] sm:text-4xl">
            {isMulti ? `${data.total_items} Foods Detected` : data.prediction?.food_name || data.food_name}
          </h1>
          <p className="mt-1 text-sm text-muted">
            {isMulti 
              ? 'Analyzed multiple items in your meal' 
              : 'Single food item identified'}
          </p>
        </div>
        <button 
          type="button" 
          onClick={onNewScan} 
          disabled={loading} 
          className="inline-flex min-h-10 items-center gap-2 rounded-lg px-4 text-sm font-medium text-muted transition-colors hover:text-ink disabled:opacity-50"
        >
          <ArrowLeft size={16} /> New scan
        </button>
      </div>

      <div className="grid gap-6 lg:grid-cols-[1fr_380px]">
        {/* Main Content */}
        <div className="space-y-6">
          {/* Image Preview */}
          <div className="overflow-hidden rounded-2xl border border-white/10 bg-white/[0.025]">
            {data.image_preview ? (
              <img 
                src={data.image_preview} 
                alt="Scanned meal" 
                className="aspect-[4/3] w-full object-cover" 
              />
            ) : (
              <div className="aspect-[4/3] w-full bg-sage/50 flex items-center justify-center">
                <Sparkles className="w-12 h-12 text-muted" />
              </div>
            )}
          </div>

          {/* Individual Detections (Multi-Food) */}
          {isMulti && data.detections && (
            <div className="space-y-4">
              <h2 className="text-lg font-semibold">Individual Items</h2>
              <div className="grid gap-4 sm:grid-cols-2">
                {data.detections.map((detection, index) => (
                  <div 
                    key={index}
                    className="rounded-xl border border-white/10 bg-white/[0.035] p-4 backdrop-blur-md"
                  >
                    <div className="flex items-start justify-between mb-3">
                      <h3 className="font-semibold text-ink">{detection.food_name}</h3>
                      <span className="text-xs bg-botanical/10 text-botanical px-2 py-1 rounded-full">
                        {Math.round(detection.confidence * 100)}%
                      </span>
                    </div>
                    
                    <div className="grid grid-cols-2 gap-2 text-sm">
                      <div className="bg-sage-50 rounded-lg p-2">
                        <p className="text-xs text-muted">Calories</p>
                        <p className="font-semibold">{detection.nutrition.calories}</p>
                      </div>
                      <div className="bg-sage-50 rounded-lg p-2">
                        <p className="text-xs text-muted">Protein</p>
                        <p className="font-semibold">{detection.nutrition.protein}</p>
                      </div>
                      <div className="bg-sage-50 rounded-lg p-2">
                        <p className="text-xs text-muted">Carbs</p>
                        <p className="font-semibold">{detection.nutrition.carbs}</p>
                      </div>
                      <div className="bg-sage-50 rounded-lg p-2">
                        <p className="text-xs text-muted">Fat</p>
                        <p className="font-semibold">{detection.nutrition.fat}</p>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Nutrition Summary Sidebar */}
        <div className="space-y-4">
          {/* Total Nutrition Card */}
          <div className="rounded-2xl border border-white/10 bg-gradient-to-br from-botanical/5 to-sage/5 p-6 backdrop-blur-md">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-sm font-semibold uppercase tracking-wider text-muted">
                {isMulti ? 'Combined Nutrition' : 'Nutrition Facts'}
              </h2>
              {!isMulti && (
                <span className="text-xs bg-botanical/10 text-botanical px-3 py-1 rounded-full">
                  {Math.round((data.prediction?.confidence || data.confidence || 0) * 100)}%
                </span>
              )}
            </div>

            {/* Calories - Big */}
            <div className="mb-6 text-center border-b border-line pb-6">
              <p className="text-5xl font-bold text-ink">{totalNutrition.calories}</p>
              <p className="text-sm text-muted mt-1">Calories</p>
            </div>

            {/* Macros */}
            <div className="space-y-4">
              <div>
                <div className="flex justify-between mb-1">
                  <span className="text-sm font-medium">Protein</span>
                  <span className="text-sm font-semibold">{totalNutrition.protein}g</span>
                </div>
                <div className="h-2 bg-sage-100 rounded-full overflow-hidden">
                  <div 
                    className="h-full bg-botanical" 
                    style={{ width: `${Math.min((totalNutrition.protein / 50) * 100, 100)}%` }}
                  />
                </div>
              </div>

              <div>
                <div className="flex justify-between mb-1">
                  <span className="text-sm font-medium">Carbs</span>
                  <span className="text-sm font-semibold">{totalNutrition.carbs}g</span>
                </div>
                <div className="h-2 bg-sage-100 rounded-full overflow-hidden">
                  <div 
                    className="h-full bg-sage-500" 
                    style={{ width: `${Math.min((totalNutrition.carbs / 100) * 100, 100)}%` }}
                  />
                </div>
              </div>

              <div>
                <div className="flex justify-between mb-1">
                  <span className="text-sm font-medium">Fat</span>
                  <span className="text-sm font-semibold">{totalNutrition.fat}g</span>
                </div>
                <div className="h-2 bg-sage-100 rounded-full overflow-hidden">
                  <div 
                    className="h-full bg-amber-500" 
                    style={{ width: `${Math.min((totalNutrition.fat / 30) * 100, 100)}%` }}
                  />
                </div>
              </div>

              {totalNutrition.fiber > 0 && (
                <div>
                  <div className="flex justify-between mb-1">
                    <span className="text-sm font-medium">Fiber</span>
                    <span className="text-sm font-semibold">{totalNutrition.fiber}g</span>
                  </div>
                  <div className="h-2 bg-sage-100 rounded-full overflow-hidden">
                    <div 
                      className="h-full bg-botanical-300" 
                      style={{ width: `${Math.min((totalNutrition.fiber / 25) * 100, 100)}%` }}
                    />
                  </div>
                </div>
              )}
            </div>

            {/* Portion Info */}
            <div className="mt-6 pt-6 border-t border-line">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium">Portion Size</p>
                  <p className="text-xs text-muted mt-0.5">
                    {isMulti ? 'Combined estimate' : 'Per serving'}
                  </p>
                </div>
                <div className="flex items-center gap-3">
                  <p className="text-lg font-semibold">
                    {data.estimated_portion_g}
                    <span className="text-sm font-normal text-muted ml-1">g</span>
                  </p>
                  {!isMulti && (
                    <button
                      type="button"
                      onClick={onCalibrate}
                      disabled={loading}
                      className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-line text-botanical transition-colors hover:bg-sage/50 disabled:opacity-50"
                    >
                      <Ruler size={16} />
                    </button>
                  )}
                </div>
              </div>
            </div>
          </div>

          {/* Action Buttons */}
          <div className="space-y-3">
            <button
              type="button"
              onClick={onSaveMeal}
              disabled={loading}
              className="w-full inline-flex items-center justify-center gap-2 rounded-xl bg-botanical px-6 py-3 font-semibold text-white transition-colors hover:bg-botanical-600 disabled:opacity-50"
            >
              <BookmarkPlus size={18} />
              {isMulti ? 'Save Full Meal' : 'Save to History'}
            </button>

            <button
              type="button"
              onClick={onNewScan}
              disabled={loading}
              className="w-full inline-flex items-center justify-center gap-2 rounded-xl border border-line bg-white/[0.025] px-6 py-3 font-semibold transition-colors hover:bg-white/[0.05] disabled:opacity-50"
            >
              Scan Another
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default UnifiedResultsScreen;
