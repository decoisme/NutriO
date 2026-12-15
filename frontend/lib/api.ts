import axios from 'axios';
import { PredictionResult, CalibrationData } from '@/types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const predictFood = async (imageFile: File): Promise<PredictionResult> => {
  try {
    const formData = new FormData();
    formData.append('file', imageFile);

    const response = await api.post('/api/predict', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });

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
  try {
    const response = await api.get(`/api/nutrition/${foodId}`);
    return response.data;
  } catch (error) {
    console.error('Error getting nutrition:', error);
    throw new Error('Failed to get nutrition data.');
  }
};
