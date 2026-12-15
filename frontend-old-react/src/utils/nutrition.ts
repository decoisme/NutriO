import { NutritionData } from '../types';

export const calculateTotalNutrition = (
  nutritionPer100g: NutritionData,
  portionG: number
): NutritionData => {
  const factor = portionG / 100;
  return {
    calories: Math.round(nutritionPer100g.calories * factor),
    protein: Math.round(nutritionPer100g.protein * factor * 10) / 10,
    carbs: Math.round(nutritionPer100g.carbs * factor * 10) / 10,
    fat: Math.round(nutritionPer100g.fat * factor * 10) / 10
  };
};

export const formatNutrition = (value: number, unit: string): string => {
  return `${value}${unit}`;
};

export const getConfidenceColor = (confidence: number): string => {
  if (confidence >= 0.9) return 'text-green-600 bg-green-100';
  if (confidence >= 0.7) return 'text-yellow-600 bg-yellow-100';
  return 'text-red-600 bg-red-100';
};

export const getConfidenceLabel = (confidence: number): string => {
  if (confidence >= 0.9) return 'High Confidence';
  if (confidence >= 0.7) return 'Medium Confidence';
  return 'Low Confidence';
};
