-- NutriScan Database Schema for Supabase
-- Run this in Supabase SQL Editor to set up the database

-- Enable UUID extension (if not already enabled)
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create meals table
CREATE TABLE IF NOT EXISTS public.meals (
    id UUID DEFAULT uuid_generate_v4() PRIMARY KEY,
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
    food_name VARCHAR(100) NOT NULL,
    food_id VARCHAR(50) NOT NULL,
    portion_g FLOAT NOT NULL CHECK (portion_g > 0),
    calories FLOAT NOT NULL CHECK (calories >= 0),
    protein FLOAT NOT NULL CHECK (protein >= 0),
    carbs FLOAT NOT NULL CHECK (carbs >= 0),
    fat FLOAT NOT NULL CHECK (fat >= 0),
    confidence FLOAT NOT NULL CHECK (confidence >= 0 AND confidence <= 1),
    is_calibrated BOOLEAN DEFAULT FALSE,
    calibration_method VARCHAR(50),
    timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT TIMEZONE('utc'::text, NOW()) NOT NULL
);

-- Create index for faster queries
CREATE INDEX IF NOT EXISTS idx_meals_user_id ON public.meals(user_id);
CREATE INDEX IF NOT EXISTS idx_meals_timestamp ON public.meals(timestamp DESC);
CREATE INDEX IF NOT EXISTS idx_meals_created_at ON public.meals(created_at DESC);

-- Enable Row Level Security (RLS)
ALTER TABLE public.meals ENABLE ROW LEVEL SECURITY;

-- Policy: Allow anonymous inserts (for development without auth)
CREATE POLICY "Allow anonymous inserts" 
ON public.meals 
FOR INSERT 
TO anon
WITH CHECK (true);

-- Policy: Allow authenticated users to insert their own meals
CREATE POLICY "Users can insert own meals" 
ON public.meals 
FOR INSERT 
TO authenticated
WITH CHECK (auth.uid() = user_id);

-- Policy: Allow users to view their own meals (or all if user_id is null)
CREATE POLICY "Users can view own meals" 
ON public.meals 
FOR SELECT 
TO authenticated
USING (auth.uid() = user_id OR user_id IS NULL);

-- Policy: Allow anonymous to view all meals (for development)
CREATE POLICY "Anonymous can view all meals" 
ON public.meals 
FOR SELECT 
TO anon
USING (true);

-- Policy: Allow users to update their own meals
CREATE POLICY "Users can update own meals" 
ON public.meals 
FOR UPDATE 
TO authenticated
USING (auth.uid() = user_id)
WITH CHECK (auth.uid() = user_id);

-- Policy: Allow users to delete their own meals
CREATE POLICY "Users can delete own meals" 
ON public.meals 
FOR DELETE 
TO authenticated
USING (auth.uid() = user_id);

-- Policy: Allow anonymous to delete any meal (for development only)
CREATE POLICY "Anonymous can delete meals" 
ON public.meals 
FOR DELETE 
TO anon
USING (true);

-- Create a view for today's meals summary (optional, for analytics)
CREATE OR REPLACE VIEW public.daily_summary AS
SELECT 
    DATE(timestamp) as date,
    user_id,
    COUNT(*) as meal_count,
    SUM(calories) as total_calories,
    SUM(protein) as total_protein,
    SUM(carbs) as total_carbs,
    SUM(fat) as total_fat
FROM public.meals
GROUP BY DATE(timestamp), user_id
ORDER BY DATE(timestamp) DESC;

-- Comments for documentation
COMMENT ON TABLE public.meals IS 'Stores user meal history with nutritional information';
COMMENT ON COLUMN public.meals.user_id IS 'Foreign key to auth.users, nullable for anonymous usage';
COMMENT ON COLUMN public.meals.food_name IS 'Human-readable food name from AI prediction';
COMMENT ON COLUMN public.meals.food_id IS 'Unique food identifier (e.g., 101_pizza)';
COMMENT ON COLUMN public.meals.portion_g IS 'Portion size in grams';
COMMENT ON COLUMN public.meals.confidence IS 'AI prediction confidence (0-1)';
COMMENT ON COLUMN public.meals.is_calibrated IS 'Whether portion was calibrated by user';
COMMENT ON COLUMN public.meals.calibration_method IS 'Calibration method used (coin, credit_card, hand, plate, manual)';
COMMENT ON COLUMN public.meals.timestamp IS 'When the meal was consumed';
COMMENT ON COLUMN public.meals.created_at IS 'When the record was created';

-- Sample data for testing (optional - remove in production)
INSERT INTO public.meals (
    food_name, 
    food_id, 
    portion_g, 
    calories, 
    protein, 
    carbs, 
    fat, 
    confidence, 
    is_calibrated, 
    calibration_method, 
    timestamp
) VALUES 
(
    'Pizza', 
    '101_pizza', 
    180, 
    479, 
    19.8, 
    59.4, 
    18.0, 
    0.92, 
    true, 
    'coin', 
    NOW() - INTERVAL '2 hours'
),
(
    'Salad', 
    '103_salad', 
    250, 
    125, 
    7.5, 
    20.0, 
    2.5, 
    0.95, 
    false, 
    null, 
    NOW() - INTERVAL '5 hours'
);

-- Success message
SELECT 'Database schema created successfully!' as message;
