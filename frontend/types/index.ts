// Core data types for NutriO application

export interface NutritionData {
  calories: number;
  protein: number;
  carbs: number;
  fat: number;
}

export interface FoodPrediction {
  food_name: string;
  confidence: number;
  food_id: string;
  alternatives?: Array<{
    food_name: string;
    confidence: number;
  }>;
}

export interface PredictionResult {
  success: boolean;
  prediction: FoodPrediction;
  nutrition_per_100g: NutritionData;
  estimated_portion_g: number;
  image_preview?: string;
  is_calibrated?: boolean;
  calibration_method?: string;
}

export interface CalibrationData {
  reference_object: 'coin' | 'credit_card' | 'hand' | 'plate' | 'manual';
  reference_size_mm?: number;
  reference_pixels?: number;
  food_area_pixels?: number;
  manual_weight_g?: number;
}

export interface Meal {
  id: string;
  user_id?: string;
  food_name: string;
  food_id: string;
  portion_g: number;
  nutrition: NutritionData;
  confidence: number;
  is_calibrated: boolean;
  calibration_method?: string;
  timestamp: string;
  created_at?: string;
}

export interface User {
  id: string;
  email: string;
  created_at: string;
}

export type ViewType = 'home' | 'upload' | 'results' | 'history' | 'explainable' | 'multi';

export interface ApiError {
  message: string;
  code?: string;
  details?: unknown;
}
