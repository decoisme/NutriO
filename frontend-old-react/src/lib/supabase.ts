import { createClient } from '@supabase/supabase-js';

const supabaseUrl = process.env.REACT_APP_SUPABASE_URL || '';
const supabaseAnonKey = process.env.REACT_APP_SUPABASE_ANON_KEY || '';

if (!supabaseUrl || !supabaseAnonKey) {
  console.warn('⚠️ Supabase credentials not found. Using mock data mode.');
}

export const supabase = createClient(supabaseUrl, supabaseAnonKey);

// Database types
export interface Database {
  public: {
    Tables: {
      meals: {
        Row: {
          id: string;
          user_id: string | null;
          food_name: string;
          food_id: string;
          portion_g: number;
          calories: number;
          protein: number;
          carbs: number;
          fat: number;
          confidence: number;
          is_calibrated: boolean;
          calibration_method: string | null;
          timestamp: string;
          created_at: string;
        };
        Insert: {
          id?: string;
          user_id?: string | null;
          food_name: string;
          food_id: string;
          portion_g: number;
          calories: number;
          protein: number;
          carbs: number;
          fat: number;
          confidence: number;
          is_calibrated?: boolean;
          calibration_method?: string | null;
          timestamp: string;
          created_at?: string;
        };
        Update: {
          id?: string;
          user_id?: string | null;
          food_name?: string;
          food_id?: string;
          portion_g?: number;
          calories?: number;
          protein?: number;
          carbs?: number;
          fat?: number;
          confidence?: number;
          is_calibrated?: boolean;
          calibration_method?: string | null;
          timestamp?: string;
          created_at?: string;
        };
      };
    };
  };
}
