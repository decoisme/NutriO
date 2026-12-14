import React, { useState } from 'react';
import { Upload, Package, TrendingUp } from 'lucide-react';
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

interface Detection {
  food_name: string;
  confidence: number;
  bounding_box: number[];
  nutrition: {
    calories: number;
    protein: string;
    carbs: string;
    fat: string;
    fiber: string;
  };
}

interface MultiDetectionResult {
  detections: Detection[];
  total_items: number;
  combined_nutrition: {
    calories: number;
    protein: string;
    carbs: string;
    fat: string;
    fiber: string;
    serving_size: string;
  };
  annotated_image: string;
}

const MultiDetection: React.FC = () => {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<MultiDetectionResult | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFileUpload = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    setLoading(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('file', file);

      const response = await axios.post<MultiDetectionResult>(
        `${API_BASE_URL}/api/predict/multi`,
        formData,
        {
          headers: { 'Content-Type': 'multipart/form-data' },
        }
      );

      setResult(response.data);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Detection failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-sage-50 to-botanical-50 p-6">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <div className="flex items-center justify-center gap-2 mb-4">
            <Package className="w-8 h-8 text-botanical-600" />
            <h1 className="text-3xl font-bold text-ink-900">Multi-Food Detection</h1>
          </div>
          <p className="text-ink-600">
            Deteksi beberapa jenis makanan sekaligus dalam satu foto
          </p>
        </div>

        {/* Upload Section */}
        <div className="bg-white rounded-2xl shadow-lg p-8 mb-6">
          <label className="flex flex-col items-center justify-center border-2 border-dashed border-botanical-300 rounded-xl p-8 cursor-pointer hover:border-botanical-500 transition-colors">
            <Upload className="w-12 h-12 text-botanical-500 mb-4" />
            <span className="text-lg font-medium text-ink-700 mb-2">
              Upload Foto dengan Beberapa Makanan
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
            <p className="text-ink-600">Mendeteksi makanan... (5-10 detik)</p>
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
            {/* Annotated Image */}
            <div className="bg-white rounded-2xl shadow-lg p-8">
              <h2 className="text-2xl font-bold text-ink-900 mb-4">
                Detected: {result.total_items} Items
              </h2>
              <img
                src={result.annotated_image}
                alt="Detections"
                className="w-full rounded-xl"
              />
            </div>

            {/* Individual Detections */}
            <div className="grid md:grid-cols-2 gap-6">
              {result.detections.map((detection, index) => (
                <div
                  key={index}
                  className="bg-white rounded-2xl shadow-lg p-6"
                >
                  <div className="flex items-center justify-between mb-4">
                    <h3 className="text-xl font-bold text-ink-900">
                      {detection.food_name}
                    </h3>
                    <span className="bg-botanical-100 text-botanical-700 px-3 py-1 rounded-full text-sm font-medium">
                      {(detection.confidence * 100).toFixed(0)}%
                    </span>
                  </div>

                  <div className="grid grid-cols-2 gap-3">
                    <div className="bg-sage-50 rounded-lg p-3">
                      <p className="text-xs text-ink-600">Calories</p>
                      <p className="text-lg font-bold text-ink-900">
                        {detection.nutrition.calories}
                      </p>
                    </div>
                    <div className="bg-sage-50 rounded-lg p-3">
                      <p className="text-xs text-ink-600">Protein</p>
                      <p className="text-lg font-bold text-ink-900">
                        {detection.nutrition.protein}
                      </p>
                    </div>
                    <div className="bg-sage-50 rounded-lg p-3">
                      <p className="text-xs text-ink-600">Carbs</p>
                      <p className="text-lg font-bold text-ink-900">
                        {detection.nutrition.carbs}
                      </p>
                    </div>
                    <div className="bg-sage-50 rounded-lg p-3">
                      <p className="text-xs text-ink-600">Fat</p>
                      <p className="text-lg font-bold text-ink-900">
                        {detection.nutrition.fat}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>

            {/* Combined Nutrition */}
            <div className="bg-gradient-to-br from-botanical-500 to-botanical-600 rounded-2xl shadow-lg p-8 text-white">
              <div className="flex items-center gap-2 mb-6">
                <TrendingUp className="w-6 h-6" />
                <h2 className="text-2xl font-bold">Total Nutrition</h2>
              </div>

              <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
                <div className="bg-white/20 backdrop-blur-sm rounded-xl p-4">
                  <p className="text-sm opacity-90 mb-1">Calories</p>
                  <p className="text-3xl font-bold">
                    {result.combined_nutrition.calories}
                  </p>
                </div>
                <div className="bg-white/20 backdrop-blur-sm rounded-xl p-4">
                  <p className="text-sm opacity-90 mb-1">Protein</p>
                  <p className="text-3xl font-bold">
                    {result.combined_nutrition.protein}
                  </p>
                </div>
                <div className="bg-white/20 backdrop-blur-sm rounded-xl p-4">
                  <p className="text-sm opacity-90 mb-1">Carbs</p>
                  <p className="text-3xl font-bold">
                    {result.combined_nutrition.carbs}
                  </p>
                </div>
                <div className="bg-white/20 backdrop-blur-sm rounded-xl p-4">
                  <p className="text-sm opacity-90 mb-1">Fat</p>
                  <p className="text-3xl font-bold">
                    {result.combined_nutrition.fat}
                  </p>
                </div>
                <div className="bg-white/20 backdrop-blur-sm rounded-xl p-4">
                  <p className="text-sm opacity-90 mb-1">Fiber</p>
                  <p className="text-3xl font-bold">
                    {result.combined_nutrition.fiber}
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

export default MultiDetection;
