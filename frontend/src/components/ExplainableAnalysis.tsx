import React, { useState } from 'react';
import { Upload, Brain, Info } from 'lucide-react';
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

interface ExplanationData {
  food_name: string;
  confidence: number;
  nutrition: {
    calories: number;
    protein: string;
    carbs: string;
    fat: string;
    fiber: string;
  };
  explanation: {
    heatmap_image: string;
    focus_intensity: number;
    focus_spread: number;
    explanation: string;
  };
}

const ExplainableAnalysis: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<ExplanationData | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    setLoading(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('file', file);

      const response = await axios.post<ExplanationData>(
        `${API_BASE_URL}/api/predict/explain`,
        formData,
        {
          headers: { 'Content-Type': 'multipart/form-data' },
        }
      );

      setResult(response.data);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Analysis failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-sage-50 to-botanical-50 p-6">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <div className="flex items-center justify-center gap-2 mb-4">
            <Brain className="w-8 h-8 text-botanical-600" />
            <h1 className="text-3xl font-bold text-ink-900">Visual Analysis</h1>
          </div>
          <p className="text-ink-600">
            Lihat bagaimana AI menganalisis makanan Anda dengan heatmap visualisasi
          </p>
        </div>

        {/* Upload Section */}
        <div className="bg-white rounded-2xl shadow-lg p-8 mb-6">
          <label className="flex flex-col items-center justify-center border-2 border-dashed border-botanical-300 rounded-xl p-8 cursor-pointer hover:border-botanical-500 transition-colors">
            <Upload className="w-12 h-12 text-botanical-500 mb-4" />
            <span className="text-lg font-medium text-ink-700 mb-2">
              Upload Foto Makanan
            </span>
            <span className="text-sm text-ink-500">PNG, JPG up to 10MB</span>
            <input
              type="file"
              accept="image/*"
              onChange={handleFileUpload}
              className="hidden"
              disabled={loading}
            />
          </label>
        </div>

        {/* Loading */}
        {loading && (
          <div className="bg-white rounded-2xl shadow-lg p-8 text-center">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-botanical-600 mx-auto mb-4" />
            <p className="text-ink-600">Menganalisis gambar...</p>
          </div>
        )}

        {/* Error */}
        {error && (
          <div className="bg-red-50 border border-red-200 rounded-2xl p-6 mb-6">
            <p className="text-red-700">{error}</p>
          </div>
        )}

        {/* Results */}
        {result && (
          <div className="space-y-6">
            {/* Heatmap Visualization */}
            <div className="bg-white rounded-2xl shadow-lg p-8">
              <h2 className="text-2xl font-bold text-ink-900 mb-4">
                Model Focus Heatmap
              </h2>
              <img
                src={result.explanation.heatmap_image}
                alt="Heatmap"
                className="w-full rounded-xl mb-4"
              />
              <div className="bg-botanical-50 rounded-xl p-4">
                <div className="flex items-start gap-2">
                  <Info className="w-5 h-5 text-botanical-600 flex-shrink-0 mt-0.5" />
                  <p className="text-sm text-ink-700">
                    {result.explanation.explanation}
                  </p>
                </div>
              </div>
            </div>

            {/* Prediction Details */}
            <div className="bg-white rounded-2xl shadow-lg p-8">
              <h3 className="text-xl font-bold text-ink-900 mb-4">
                {result.food_name}
              </h3>
              <div className="grid grid-cols-2 gap-4 mb-6">
                <div className="bg-sage-50 rounded-xl p-4">
                  <p className="text-sm text-ink-600 mb-1">Confidence</p>
                  <p className="text-2xl font-bold text-botanical-600">
                    {(result.confidence * 100).toFixed(0)}%
                  </p>
                </div>
                <div className="bg-sage-50 rounded-xl p-4">
                  <p className="text-sm text-ink-600 mb-1">Focus Intensity</p>
                  <p className="text-2xl font-bold text-botanical-600">
                    {(result.explanation.focus_intensity * 100).toFixed(0)}%
                  </p>
                </div>
              </div>

              {/* Nutrition */}
              <h4 className="font-semibold text-ink-800 mb-3">Nutrition (per 100g)</h4>
              <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
                <div className="bg-gradient-to-br from-sage-50 to-white rounded-lg p-3">
                  <p className="text-xs text-ink-600">Calories</p>
                  <p className="text-lg font-bold text-ink-900">
                    {result.nutrition.calories}
                  </p>
                </div>
                <div className="bg-gradient-to-br from-sage-50 to-white rounded-lg p-3">
                  <p className="text-xs text-ink-600">Protein</p>
                  <p className="text-lg font-bold text-ink-900">
                    {result.nutrition.protein}
                  </p>
                </div>
                <div className="bg-gradient-to-br from-sage-50 to-white rounded-lg p-3">
                  <p className="text-xs text-ink-600">Carbs</p>
                  <p className="text-lg font-bold text-ink-900">
                    {result.nutrition.carbs}
                  </p>
                </div>
                <div className="bg-gradient-to-br from-sage-50 to-white rounded-lg p-3">
                  <p className="text-xs text-ink-600">Fat</p>
                  <p className="text-lg font-bold text-ink-900">
                    {result.nutrition.fat}
                  </p>
                </div>
                <div className="bg-gradient-to-br from-sage-50 to-white rounded-lg p-3">
                  <p className="text-xs text-ink-600">Fiber</p>
                  <p className="text-lg font-bold text-ink-900">
                    {result.nutrition.fiber}
                  </p>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default ExplainableAnalysis;
