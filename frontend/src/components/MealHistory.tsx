import React, { useState } from 'react';
import { Meal } from '../types';
import { formatDate, formatTime } from '../utils/format';

interface MealHistoryProps {
  meals: Meal[];
  onDeleteMeal: (mealId: string) => void;
  onNewScan: () => void;
}

const MealHistory: React.FC<MealHistoryProps> = ({ meals, onDeleteMeal, onNewScan }) => {
  const [expandedMeal, setExpandedMeal] = useState<string | null>(null);

  const toggleExpand = (mealId: string) => {
    setExpandedMeal(expandedMeal === mealId ? null : mealId);
  };

  const totalCalories = meals.reduce((sum, meal) => sum + meal.nutrition.calories, 0);
  const totalProtein = meals.reduce((sum, meal) => sum + meal.nutrition.protein, 0);
  const totalCarbs = meals.reduce((sum, meal) => sum + meal.nutrition.carbs, 0);
  const totalFat = meals.reduce((sum, meal) => sum + meal.nutrition.fat, 0);

  if (meals.length === 0) {
    return (
      <div className="bg-white rounded-xl shadow-lg p-12 text-center">
        <div className="text-6xl mb-4">📊</div>
        <h2 className="text-2xl font-bold text-gray-800 mb-2">No Meals Logged Yet</h2>
        <p className="text-gray-600 mb-8">
          Start scanning your meals to track your nutrition over time
        </p>
        <button
          onClick={onNewScan}
          className="bg-primary-600 hover:bg-primary-700 text-white font-semibold py-3 px-8 rounded-lg transition-colors inline-block"
        >
          📸 Scan Your First Meal
        </button>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Summary Stats */}
      <div className="bg-white rounded-xl shadow-lg p-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-4">📊 Today's Summary</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="text-center">
            <div className="text-3xl font-bold text-red-600">{totalCalories}</div>
            <div className="text-sm text-gray-600 mt-1">Total Calories</div>
          </div>
          <div className="text-center">
            <div className="text-3xl font-bold text-blue-600">{totalProtein.toFixed(1)}g</div>
            <div className="text-sm text-gray-600 mt-1">Protein</div>
          </div>
          <div className="text-center">
            <div className="text-3xl font-bold text-yellow-600">{totalCarbs.toFixed(1)}g</div>
            <div className="text-sm text-gray-600 mt-1">Carbs</div>
          </div>
          <div className="text-center">
            <div className="text-3xl font-bold text-purple-600">{totalFat.toFixed(1)}g</div>
            <div className="text-sm text-gray-600 mt-1">Fat</div>
          </div>
        </div>
        <p className="text-xs text-gray-500 mt-4 text-center">
          Based on {meals.length} meal{meals.length !== 1 ? 's' : ''}
        </p>
      </div>

      {/* Meal List */}
      <div className="bg-white rounded-xl shadow-lg overflow-hidden">
        <div className="px-6 py-4 bg-gray-50 border-b">
          <h3 className="text-lg font-bold text-gray-800">Meal History</h3>
        </div>
        
        <div className="divide-y">
          {meals.map((meal) => (
            <div key={meal.id} className="p-4 hover:bg-gray-50 transition-colors">
              <div
                onClick={() => toggleExpand(meal.id)}
                className="cursor-pointer"
              >
                <div className="flex items-center justify-between">
                  <div className="flex-1">
                    <h4 className="font-semibold text-gray-800 text-lg">{meal.food_name}</h4>
                    <div className="flex items-center space-x-3 mt-1 text-sm text-gray-600">
                      <span>⏰ {formatTime(meal.timestamp)}</span>
                      <span>•</span>
                      <span>📅 {formatDate(meal.timestamp)}</span>
                      <span>•</span>
                      <span>⚖️ {meal.portion_g}g</span>
                      {meal.is_calibrated && (
                        <>
                          <span>•</span>
                          <span className="text-blue-600 font-medium">✓ Calibrated</span>
                        </>
                      )}
                    </div>
                  </div>
                  
                  <div className="text-right">
                    <div className="text-2xl font-bold text-gray-800">
                      {meal.nutrition.calories}
                    </div>
                    <div className="text-xs text-gray-500">calories</div>
                  </div>
                </div>
              </div>

              {expandedMeal === meal.id && (
                <div className="mt-4 pt-4 border-t">
                  <div className="grid grid-cols-3 gap-4 mb-4">
                    <div className="bg-blue-50 rounded-lg p-3 text-center">
                      <div className="text-xl font-bold text-blue-600">{meal.nutrition.protein}g</div>
                      <div className="text-xs text-blue-700 mt-1">Protein</div>
                    </div>
                    <div className="bg-yellow-50 rounded-lg p-3 text-center">
                      <div className="text-xl font-bold text-yellow-600">{meal.nutrition.carbs}g</div>
                      <div className="text-xs text-yellow-700 mt-1">Carbs</div>
                    </div>
                    <div className="bg-purple-50 rounded-lg p-3 text-center">
                      <div className="text-xl font-bold text-purple-600">{meal.nutrition.fat}g</div>
                      <div className="text-xs text-purple-700 mt-1">Fat</div>
                    </div>
                  </div>

                  <div className="flex items-center justify-between text-sm text-gray-600">
                    <div>
                      <span className="font-medium">Confidence:</span>{' '}
                      {Math.round(meal.confidence * 100)}%
                    </div>
                    {meal.calibration_method && (
                      <div>
                        <span className="font-medium">Method:</span>{' '}
                        {meal.calibration_method.replace('_', ' ')}
                      </div>
                    )}
                  </div>

                  <button
                    onClick={() => onDeleteMeal(meal.id)}
                    className="mt-4 w-full bg-red-50 hover:bg-red-100 text-red-600 font-medium py-2 px-4 rounded-lg transition-colors text-sm"
                  >
                    🗑️ Delete Meal
                  </button>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>

      {/* New Scan Button */}
      <button
        onClick={onNewScan}
        className="w-full bg-primary-600 hover:bg-primary-700 text-white font-semibold py-4 px-6 rounded-lg transition-colors shadow-lg"
      >
        📸 Scan New Meal
      </button>
    </div>
  );
};

export default MealHistory;
