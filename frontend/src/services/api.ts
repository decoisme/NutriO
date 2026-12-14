import axios from 'axios';
import { PredictionResult, CalibrationData } from '../types';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
const USE_MOCK_DATA = process.env.REACT_APP_USE_MOCK_DATA === 'true';

const api = axios.create({
  baseURL: API_URL,
  timeout: 30000, // 30 seconds for ML inference
  headers: {
    'Content-Type': 'application/json',
  },
});

// Mock data for development before backend is ready
const mockPredictionData: PredictionResult = {
  success: true,
  prediction: {
    food_name: 'Pizza',
    confidence: 0.92,
    food_id: '101_pizza',
    alternatives: [
      { food_name: 'Flatbread', confidence: 0.05 },
      { food_name: 'Focaccia', confidence: 0.02 },
      { food_name: 'Calzone', confidence: 0.01 }
    ]
  },
  nutrition_per_100g: {
    calories: 266,
    protein: 11.0,
    carbs: 33.0,
    fat: 10.0
  },
  estimated_portion_g: 150
};

const mockPredictions = [
  {
    ...mockPredictionData,
    prediction: { ...mockPredictionData.prediction, food_name: 'Pizza', food_id: '101_pizza' }
  },
  {
    ...mockPredictionData,
    prediction: { food_name: 'Burger', confidence: 0.88, food_id: '102_burger', alternatives: [] },
    nutrition_per_100g: { calories: 295, protein: 17.0, carbs: 24.0, fat: 14.0 },
    estimated_portion_g: 200
  },
  {
    ...mockPredictionData,
    prediction: { food_name: 'Salad', confidence: 0.95, food_id: '103_salad', alternatives: [] },
    nutrition_per_100g: { calories: 50, protein: 3.0, carbs: 8.0, fat: 1.0 },
    estimated_portion_g: 250
  },
  {
    ...mockPredictionData,
    prediction: { food_name: 'Rice', confidence: 0.90, food_id: '104_rice', alternatives: [] },
    nutrition_per_100g: { calories: 130, protein: 2.7, carbs: 28.0, fat: 0.3 },
    estimated_portion_g: 180
  }
];

export const predictFood = async (imageFile: File): Promise<PredictionResult> => {
  if (USE_MOCK_DATA) {
    console.log('🔧 Using mock data for development');
    
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 2000));
    
    // Random prediction for variety
    const randomPrediction = mockPredictions[Math.floor(Math.random() * mockPredictions.length)];
    
    // Create image preview URL
    const imagePreview = URL.createObjectURL(imageFile);
    
    return {
      ...randomPrediction,
      image_preview: imagePreview
    };
  }

  try {
    const formData = new FormData();
    formData.append('file', imageFile);  // Backend expects 'file', not 'image'

    const response = await api.post('/api/predict', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });

    // Transform backend response to match frontend PredictionResult interface
    const backendData = response.data;
    
    return {
      success: true,
      prediction: {
        food_name: backendData.food_name,
        confidence: backendData.confidence,
        food_id: `food_${backendData.food_name.toLowerCase().replace(/\s+/g, '_')}`,
        alternatives: backendData.alternatives || []
      },
      nutrition_per_100g: backendData.nutrition_per_100g || backendData.nutrition,
      estimated_portion_g: backendData.estimated_portion_g || 150,
      image_preview: URL.createObjectURL(imageFile)
    };
  } catch (error) {
    console.error('Error predicting food:', error);
    throw new Error('Failed to predict food. Please try again.');
  }
};

export const calibratePortion = async (
  foodId: string,
  calibrationData: CalibrationData
): Promise<{ calibrated_portion_g: number; nutrition_total: any }> => {
  if (USE_MOCK_DATA) {
    console.log('🔧 Using mock calibration');
    
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    // Mock calibration: increase portion by 20%
    const basePortion = 150;
    const calibratedPortion = calibrationData.manual_weight_g || Math.round(basePortion * 1.2);
    
    return {
      calibrated_portion_g: calibratedPortion,
      nutrition_total: {
        calories: Math.round(266 * calibratedPortion / 100),
        protein: Math.round(11.0 * calibratedPortion / 100 * 10) / 10,
        carbs: Math.round(33.0 * calibratedPortion / 100 * 10) / 10,
        fat: Math.round(10.0 * calibratedPortion / 100 * 10) / 10
      }
    };
  }

  try {
    const response = await api.post('/api/calibrate', {
      food_id: foodId,
      ...calibrationData
    });

    return response.data;
  } catch (error) {
    console.error('Error calibrating portion:', error);
    throw new Error('Failed to calibrate portion. Please try again.');
  }
};

export const getNutrition = async (foodId: string): Promise<any> => {
  if (USE_MOCK_DATA) {
    return mockPredictionData.nutrition_per_100g;
  }

  try {
    const response = await api.get(`/api/nutrition/${foodId}`);
    return response.data;
  } catch (error) {
    console.error('Error getting nutrition:', error);
    throw new Error('Failed to get nutrition data.');
  }
};
