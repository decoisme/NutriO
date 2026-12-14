import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import UploadScreen from './components/UploadScreen';
import ResultsScreen from './components/ResultsScreen';
import MealHistory from './components/MealHistory';
import CalibrationPanel from './components/CalibrationPanel';
import { ViewType, PredictionResult, Meal, CalibrationData } from './types';
import { predictFood, calibratePortion } from './services/api';
import { saveMeal, getMeals, deleteMeal } from './services/supabaseService';
import { calculateTotalNutrition } from './utils/nutrition';

function App() {
  const [currentView, setCurrentView] = useState<ViewType>('upload');
  const [predictionData, setPredictionData] = useState<PredictionResult | null>(null);
  const [mealHistory, setMealHistory] = useState<Meal[]>([]);
  const [showCalibration, setShowCalibration] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Load meal history on mount
  useEffect(() => {
    loadMealHistory();
  }, []);

  const loadMealHistory = async () => {
    try {
      // For now, load all meals (no user filter)
      // When auth is implemented, pass user ID
      const meals = await getMeals();
      setMealHistory(meals);
    } catch (err) {
      console.error('Failed to load meal history:', err);
      // Silently fail - not critical for app function
    }
  };

  const handleImageUpload = async (imageFile: File) => {
    setLoading(true);
    setError(null);
    
    try {
      const result = await predictFood(imageFile);
      setPredictionData(result);
      setCurrentView('results');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
      console.error('Upload error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleCalibrate = async (calibrationData: CalibrationData) => {
    if (!predictionData) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const result = await calibratePortion(
        predictionData.prediction.food_id,
        calibrationData
      );
      
      const updatedPrediction: PredictionResult = {
        ...predictionData,
        estimated_portion_g: result.calibrated_portion_g,
        is_calibrated: true,
        calibration_method: calibrationData.reference_object
      };
      
      setPredictionData(updatedPrediction);
      setShowCalibration(false);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Calibration failed');
      console.error('Calibration error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleSaveMeal = async () => {
    if (!predictionData) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const totalNutrition = calculateTotalNutrition(
        predictionData.nutrition_per_100g,
        predictionData.estimated_portion_g
      );
      
      const mealData: Omit<Meal, 'id' | 'created_at'> = {
        food_name: predictionData.prediction.food_name,
        food_id: predictionData.prediction.food_id,
        portion_g: predictionData.estimated_portion_g,
        nutrition: totalNutrition,
        confidence: predictionData.prediction.confidence,
        is_calibrated: predictionData.is_calibrated || false,
        calibration_method: predictionData.calibration_method,
        timestamp: new Date().toISOString()
      };
      
      const savedMeal = await saveMeal(mealData);
      setMealHistory([savedMeal, ...mealHistory]);
      
      // Show success message
      alert('✅ Meal saved to history!');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to save meal');
      console.error('Save meal error:', err);
      
      // Fallback: save to local state only
      const localMeal: Meal = {
        id: Date.now().toString(),
        food_name: predictionData.prediction.food_name,
        food_id: predictionData.prediction.food_id,
        portion_g: predictionData.estimated_portion_g,
        nutrition: calculateTotalNutrition(
          predictionData.nutrition_per_100g,
          predictionData.estimated_portion_g
        ),
        confidence: predictionData.prediction.confidence,
        is_calibrated: predictionData.is_calibrated || false,
        calibration_method: predictionData.calibration_method,
        timestamp: new Date().toISOString()
      };
      
      setMealHistory([localMeal, ...mealHistory]);
      alert('⚠️ Saved locally (database unavailable)');
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteMeal = async (mealId: string) => {
    if (!confirm('Are you sure you want to delete this meal?')) return;
    
    try {
      await deleteMeal(mealId);
      setMealHistory(mealHistory.filter(meal => meal.id !== mealId));
    } catch (err) {
      console.error('Delete meal error:', err);
      // Still remove from local state
      setMealHistory(mealHistory.filter(meal => meal.id !== mealId));
    }
  };

  const handleNewScan = () => {
    setPredictionData(null);
    setShowCalibration(false);
    setError(null);
    setCurrentView('upload');
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Header 
        currentView={currentView}
        onNavigate={setCurrentView}
        mealCount={mealHistory.length}
      />
      
      <main className="container mx-auto px-4 py-8 max-w-4xl">
        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
            <p className="font-medium">Error</p>
            <p className="text-sm mt-1">{error}</p>
          </div>
        )}
        
        {currentView === 'upload' && (
          <UploadScreen 
            onImageUpload={handleImageUpload}
            loading={loading}
          />
        )}
        
        {currentView === 'results' && predictionData && (
          <>
            <ResultsScreen 
              data={predictionData}
              onCalibrate={() => setShowCalibration(true)}
              onSaveMeal={handleSaveMeal}
              onNewScan={handleNewScan}
              loading={loading}
            />
            
            {showCalibration && (
              <CalibrationPanel
                currentPortion={predictionData.estimated_portion_g}
                onCalibrate={handleCalibrate}
                onClose={() => setShowCalibration(false)}
                loading={loading}
              />
            )}
          </>
        )}
        
        {currentView === 'history' && (
          <MealHistory 
            meals={mealHistory}
            onDeleteMeal={handleDeleteMeal}
            onNewScan={handleNewScan}
          />
        )}
      </main>
      
      <footer className="mt-16 py-6 text-center text-gray-500 text-sm border-t">
        <p className="font-medium">NutriScan - Deep Learning Project COSC6051001</p>
        <p className="mt-1 text-xs">
          ⚠️ Nutritional estimates are approximate. Not medical advice.
        </p>
        <p className="mt-2 text-xs text-gray-400">
          Built with React + TypeScript + Supabase
        </p>
      </footer>
    </div>
  );
}

export default App;
