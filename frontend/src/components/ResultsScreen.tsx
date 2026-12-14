import React from 'react';
import { PredictionResult } from '../types';
import { calculateTotalNutrition } from '../utils/nutrition';
import { getConfidenceColor, getConfidenceLabel } from '../utils/nutrition';

interface ResultsScreenProps {
  data: PredictionResult;
  onCalibrate: () => void;
  onSaveMeal: () => void;
  onNewScan: () => void;
  loading: boolean;
}

const ResultsScreen: React.FC<ResultsScreenProps> = ({
  data,
  onCalibrate,
  onSaveMeal,
  onNewScan,
  loading
}) => {
  const totalNutrition = calculateTotalNutrition(
    data.nutrition_per_100g,
    data.estimated_portion_g
  );

  const confidencePercent = Math.round(data.prediction.confidence * 100);

  return (
    <div className="space-y-6">
      {/* Image Preview */}
      {data.image_preview && (
        <div className="bg-white rounded-xl shadow-lg overflow-hidden">
          <img 
            src={data.image_preview} 
            alt="Uploaded food" 
            className="w-full max-h-80 object-cover"
          />
        </div>
      )}

      {/* Prediction Results */}
      <div className="bg-white rounded-xl shadow-lg p-6">
        <div className="flex items-start justify-between mb-4">
          <div>
            <h2 className="text-3xl font-bold text-gray-800 mb-2">
              {data.prediction.food_name}
            </h2>
            <div className="flex items-center space-x-2">
              <span className={`px-3 py-1 rounded-full text-sm font-medium ${getConfidenceColor(data.prediction.confidence)}`}>
                {confidencePercent}% {getConfidenceLabel(data.prediction.confidence)}
              </span>
              {data.is_calibrated && (
                <span className="px-3 py-1 rounded-full text-sm font-medium bg-blue-100 text-blue-700">
                  ✓ Calibrated
                </span>
              )}
            </div>
          </div>
          
          <div className="text-right">
            <p className="text-sm text-gray-600">Estimated Portion</p>
            <p className="text-2xl font-bold text-primary-600">{data.estimated_portion_g}g</p>
          </div>
        </div>

        {/* Alternative Predictions */}
        {data.prediction.alternatives && data.prediction.alternatives.length > 0 && (
          <div className="mt-4 pt-4 border-t">
            <p className="text-sm text-gray-600 mb-2">Other possibilities:</p>
            <div className="flex flex-wrap gap-2">
              {data.prediction.alternatives.map((alt, idx) => (
                <span 
                  key={idx}
                  className="px-3 py-1 bg-gray-100 text-gray-700 text-sm rounded-full"
                >
                  {alt.food_name} ({Math.round(alt.confidence * 100)}%)
                </span>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Nutritional Information */}
      <div className="bg-white rounded-xl shadow-lg p-6">
        <h3 className="text-xl font-bold text-gray-800 mb-4">📊 Nutritional Information</h3>
        
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <div className="bg-gradient-to-br from-red-50 to-red-100 rounded-lg p-4 text-center">
            <div className="text-3xl font-bold text-red-600">{totalNutrition.calories}</div>
            <div className="text-sm text-red-700 font-medium mt-1">Calories</div>
            <div className="text-xs text-red-600 mt-1">kcal</div>
          </div>
          
          <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4 text-center">
            <div className="text-3xl font-bold text-blue-600">{totalNutrition.protein}</div>
            <div className="text-sm text-blue-700 font-medium mt-1">Protein</div>
            <div className="text-xs text-blue-600 mt-1">grams</div>
          </div>
          
          <div className="bg-gradient-to-br from-yellow-50 to-yellow-100 rounded-lg p-4 text-center">
            <div className="text-3xl font-bold text-yellow-600">{totalNutrition.carbs}</div>
            <div className="text-sm text-yellow-700 font-medium mt-1">Carbs</div>
            <div className="text-xs text-yellow-600 mt-1">grams</div>
          </div>
          
          <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-lg p-4 text-center">
            <div className="text-3xl font-bold text-purple-600">{totalNutrition.fat}</div>
            <div className="text-sm text-purple-700 font-medium mt-1">Fat</div>
            <div className="text-xs text-purple-600 mt-1">grams</div>
          </div>
        </div>

        <div className="bg-gray-50 rounded-lg p-4 text-sm text-gray-600">
          <p className="font-medium mb-2">Per 100g:</p>
          <div className="grid grid-cols-4 gap-2 text-center">
            <div>
              <span className="text-gray-800 font-semibold">{data.nutrition_per_100g.calories}</span>
              <span className="text-xs block">kcal</span>
            </div>
            <div>
              <span className="text-gray-800 font-semibold">{data.nutrition_per_100g.protein}g</span>
              <span className="text-xs block">protein</span>
            </div>
            <div>
              <span className="text-gray-800 font-semibold">{data.nutrition_per_100g.carbs}g</span>
              <span className="text-xs block">carbs</span>
            </div>
            <div>
              <span className="text-gray-800 font-semibold">{data.nutrition_per_100g.fat}g</span>
              <span className="text-xs block">fat</span>
            </div>
          </div>
        </div>
      </div>

      {/* Action Buttons */}
      <div className="bg-white rounded-xl shadow-lg p-6 space-y-3">
        <button
          onClick={onCalibrate}
          disabled={loading}
          className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold py-3 px-6 rounded-lg transition-colors flex items-center justify-center space-x-2"
        >
          <span>📏</span>
          <span>{data.is_calibrated ? 'Re-calibrate' : 'Calibrate Portion Size'}</span>
        </button>
        
        <button
          onClick={onSaveMeal}
          disabled={loading}
          className="w-full bg-primary-600 hover:bg-primary-700 disabled:bg-gray-400 text-white font-semibold py-3 px-6 rounded-lg transition-colors flex items-center justify-center space-x-2"
        >
          <span>💾</span>
          <span>Save to Meal History</span>
        </button>
        
        <button
          onClick={onNewScan}
          disabled={loading}
          className="w-full bg-gray-200 hover:bg-gray-300 text-gray-800 font-semibold py-3 px-6 rounded-lg transition-colors"
        >
          Scan Another Food
        </button>
      </div>

      {/* Warning Disclaimer */}
      <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 text-sm text-yellow-800">
        <p className="font-medium mb-1">⚠️ Important Note:</p>
        <p>
          Nutritional values are estimates based on AI analysis. Actual values may vary.
          For medical dietary needs, consult a registered dietitian or healthcare provider.
        </p>
      </div>
    </div>
  );
};

export default ResultsScreen;
