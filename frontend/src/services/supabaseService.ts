import { supabase } from '../lib/supabase';
import { Meal } from '../types';

export const saveMeal = async (meal: Omit<Meal, 'id' | 'created_at'>): Promise<Meal> => {
  const { data, error } = await supabase
    .from('meals')
    .insert({
      user_id: meal.user_id || null,
      food_name: meal.food_name,
      food_id: meal.food_id,
      portion_g: meal.portion_g,
      calories: meal.nutrition.calories,
      protein: meal.nutrition.protein,
      carbs: meal.nutrition.carbs,
      fat: meal.nutrition.fat,
      confidence: meal.confidence,
      is_calibrated: meal.is_calibrated,
      calibration_method: meal.calibration_method || null,
      timestamp: meal.timestamp
    })
    .select()
    .single();

  if (error) {
    console.error('Error saving meal:', error);
    throw new Error('Failed to save meal to database');
  }

  return {
    id: data.id,
    user_id: data.user_id || undefined,
    food_name: data.food_name,
    food_id: data.food_id,
    portion_g: data.portion_g,
    nutrition: {
      calories: data.calories,
      protein: data.protein,
      carbs: data.carbs,
      fat: data.fat
    },
    confidence: data.confidence,
    is_calibrated: data.is_calibrated,
    calibration_method: data.calibration_method || undefined,
    timestamp: data.timestamp,
    created_at: data.created_at
  };
};

export const getMeals = async (userId?: string): Promise<Meal[]> => {
  let query = supabase
    .from('meals')
    .select('*')
    .order('timestamp', { ascending: false });

  if (userId) {
    query = query.eq('user_id', userId);
  }

  const { data, error } = await query;

  if (error) {
    console.error('Error fetching meals:', error);
    throw new Error('Failed to fetch meals');
  }

  return (data || []).map(meal => ({
    id: meal.id,
    user_id: meal.user_id || undefined,
    food_name: meal.food_name,
    food_id: meal.food_id,
    portion_g: meal.portion_g,
    nutrition: {
      calories: meal.calories,
      protein: meal.protein,
      carbs: meal.carbs,
      fat: meal.fat
    },
    confidence: meal.confidence,
    is_calibrated: meal.is_calibrated,
    calibration_method: meal.calibration_method || undefined,
    timestamp: meal.timestamp,
    created_at: meal.created_at
  }));
};

export const deleteMeal = async (mealId: string): Promise<void> => {
  const { error } = await supabase
    .from('meals')
    .delete()
    .eq('id', mealId);

  if (error) {
    console.error('Error deleting meal:', error);
    throw new Error('Failed to delete meal');
  }
};

export const getCurrentUser = async () => {
  const { data: { user } } = await supabase.auth.getUser();
  return user;
};
