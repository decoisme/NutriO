import React, { useState, useEffect } from 'react';
import { AlertCircle, Upload, Camera } from 'lucide-react';
import DigitalSerenityLandingPage from './components/ui/digital-serenity-animated-landing-page';
import Header from './components/Header';
import UploadScreen from './components/UploadScreen';
import LiveDetection from './components/LiveDetection';
import UnifiedResultsScreen from './components/UnifiedResultsScreen';
import MealHistory from './components/MealHistory';
import CalibrationPanel from './components/CalibrationPanel';
import ExplainableAnalysis from './components/ExplainableAnalysis';
import MultiDetection from './components/MultiDetection';
import { ViewType, PredictionResult, Meal, CalibrationData } from './types';
import { predictFood, calibratePortion } from './services/api';
import { saveMeal, getMeals, deleteMeal } from './services/supabaseService';
import { calculateTotalNutrition } from './utils/nutrition';

function App() {
  const [currentView, setCurrentView] = useState<ViewType>('home');
  const [predictionData, setPredictionData] = useState<PredictionResult | null>(null);
  const [mealHistory, setMealHistory] = useState<Meal[]>([]);
  const [showCalibration, setShowCalibration] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [uploadMode, setUploadMode] = useState<'upload' | 'live'>('upload');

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

  const handleImageUpload = async (imageFile: File, existingResult?: any) => {
    setLoading(true);
    setError(null);
    
    try {
      // If we already have a result from live detection, use it
      if (existingResult) {
        setPredictionData(existingResult);
        setCurrentView('results');
      } else {
        const result = await predictFood(imageFile);
        setPredictionData(result);
        setCurrentView('results');
      }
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
    if (!window.confirm('Are you sure you want to delete this meal?')) return;
    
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
    <div className="flex min-h-screen flex-col bg-canvas text-ink">
      <Header 
        currentView={currentView}
        onNavigate={setCurrentView}
        mealCount={mealHistory.length}
      />
      
      <main id="main-content" className={currentView === 'home' ? 'w-full flex-1' : 'mx-auto w-full max-w-content flex-1 px-4 py-8 sm:px-8 sm:py-12'}>
        {error && currentView !== 'home' && (
          <div role="alert" className="mb-6 flex gap-3 rounded-2xl border border-danger/30 bg-[#271719] p-4 text-danger">
            <AlertCircle aria-hidden="true" size={18} className="mt-0.5 shrink-0" />
            <div>
              <p className="font-semibold">We couldn’t complete that</p>
              <p className="mt-1 text-sm">{error}</p>
            </div>
          </div>
        )}
        
        {currentView === 'home' && (
          <DigitalSerenityLandingPage onStartScan={() => setCurrentView('upload')} />
        )}

        {currentView === 'upload' && (
          <div className="space-y-6">
            {/* Mode Toggle */}
            <div className="flex justify-center">
              <div className="inline-flex rounded-full border border-white/10 bg-white/[0.035] p-1 shadow-subtle backdrop-blur-md">
                <button
                  onClick={() => setUploadMode('upload')}
                  className={`flex items-center justify-center gap-2 rounded-full px-5 py-2.5 text-sm font-semibold transition-all ${
                    uploadMode === 'upload'
                      ? 'bg-botanical text-canvas shadow-sm'
                      : 'text-muted hover:text-ink'
                  }`}
                >
                  <Upload size={16} strokeWidth={2} />
                  Upload Photo
                </button>
                <button
                  onClick={() => setUploadMode('live')}
                  className={`flex items-center justify-center gap-2 rounded-full px-5 py-2.5 text-sm font-semibold transition-all ${
                    uploadMode === 'live'
                      ? 'bg-botanical text-canvas shadow-sm'
                      : 'text-muted hover:text-ink'
                  }`}
                >
                  <Camera size={16} strokeWidth={2} />
                  Live Detection
                </button>
              </div>
            </div>

            {/* Upload or Live Detection */}
            {uploadMode === 'upload' ? (
              <UploadScreen 
                onImageUpload={handleImageUpload}
                loading={loading}
              />
            ) : (
              <LiveDetection
                onDetectionComplete={handleImageUpload}
                apiUrl={process.env.REACT_APP_API_URL || 'http://localhost:8000'}
              />
            )}
          </div>
        )}
        
        {currentView === 'results' && predictionData && (
          <>
            <UnifiedResultsScreen 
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

        {currentView === 'explainable' && (
          <ExplainableAnalysis />
        )}

        {currentView === 'multi' && (
          <MultiDetection />
        )}
      </main>
      
      {currentView !== 'home' && (
        <footer className="mt-12 border-t border-white/10 bg-[#09090B]/80 px-4 py-6 backdrop-blur-md text-center text-sm text-muted sm:px-8">
          <p className="font-medium text-ink">NutriO</p>
          <p className="mt-1 text-xs">Nutrition values are estimates and are not medical advice.</p>
        </footer>
      )}
    </div>
  );
}

export default App;
