"""
TKPI Nutrition Matcher
Matches Food-101 predictions to TKPI Indonesian food database
"""

import pandas as pd
from pathlib import Path
from difflib import SequenceMatcher
from typing import Optional, Dict, Tuple, List
import logging
import re

logger = logging.getLogger(__name__)

class TKPIMatcher:
    """
    Match food names to TKPI database using fuzzy matching
    Priority: TKPI (Indonesian) > USDA (Global)
    """
    
    def __init__(self, data_dir: Optional[Path] = None):
        """Initialize TKPI matcher with nutrition database"""
        
        if data_dir is None:
            data_dir = Path(__file__).parent / "data"
        
        self.data_dir = data_dir
        self.df_full = None
        self.df_tkpi = None
        self.df_myfcd = None
        
        # Load datasets
        self._load_datasets()
        
        # Build search index
        self._build_index()
    
    def _load_datasets(self):
        """Load TKPI nutrition datasets"""
        
        try:
            # Load integrated dataset
            nutrition_path = self.data_dir / "nutrition_repository.csv"
            if nutrition_path.exists():
                self.df_full = pd.read_csv(nutrition_path)
                logger.info(f"Loaded nutrition repository: {len(self.df_full)} items")
                
                # Separate by source
                if 'sumber' in self.df_full.columns:
                    self.df_tkpi = self.df_full[self.df_full['sumber'] == 'TKPI'].copy()
                    self.df_myfcd = self.df_full[self.df_full['sumber'] == 'MyFCD'].copy()
                    logger.info(f"  - TKPI: {len(self.df_tkpi)} items")
                    logger.info(f"  - MyFCD: {len(self.df_myfcd)} items")
                else:
                    self.df_tkpi = self.df_full.copy()
            
            # Fallback to TKPI enriched
            if self.df_tkpi is None or len(self.df_tkpi) == 0:
                tkpi_path = self.data_dir / "tkpi_enriched.csv"
                if tkpi_path.exists():
                    self.df_tkpi = pd.read_csv(tkpi_path)
                    logger.info(f"Loaded TKPI enriched: {len(self.df_tkpi)} items")
            
            if self.df_tkpi is None or len(self.df_tkpi) == 0:
                logger.warning("No TKPI data loaded!")
                self.df_tkpi = pd.DataFrame()
                
        except Exception as e:
            logger.error(f"Error loading TKPI datasets: {e}")
            self.df_tkpi = pd.DataFrame()
            self.df_myfcd = pd.DataFrame()
    
    def _build_index(self):
        """Build search index for fast matching"""
        
        if self.df_tkpi is not None and len(self.df_tkpi) > 0:
            # Normalize food names for matching
            name_col = None
            
            if 'food_name_original' in self.df_tkpi.columns:
                name_col = 'food_name_original'
            elif 'food_name_normalized' in self.df_tkpi.columns:
                name_col = 'food_name_normalized'
            elif 'nama_pangan' in self.df_tkpi.columns:
                name_col = 'nama_pangan'
            
            if name_col:
                self.df_tkpi['nama_normalized'] = self.df_tkpi[name_col].apply(
                    self._normalize_name
                )
                self.df_tkpi['nama_display'] = self.df_tkpi[name_col]
                logger.info(f"Built index from column: {name_col}")
            else:
                logger.warning("No food name column found in TKPI data")
    
    def _normalize_name(self, name: str) -> str:
        """Normalize food name for matching"""
        if pd.isna(name):
            return ""
        
        # Lowercase
        name = str(name).lower().strip()
        
        # Remove special characters
        name = re.sub(r'[^\w\s]', ' ', name)
        
        # Remove extra spaces
        name = re.sub(r'\s+', ' ', name)
        
        return name
    
    def _similarity_score(self, str1: str, str2: str) -> float:
        """Calculate similarity score between two strings"""
        
        # Exact match
        if str1 == str2:
            return 1.0
        
        # Substring match
        if str1 in str2 or str2 in str1:
            return 0.9
        
        # Sequence matcher
        return SequenceMatcher(None, str1, str2).ratio()
    
    def find_match(
        self, 
        food_name: str, 
        threshold: float = 0.6,
        top_k: int = 3
    ) -> List[Tuple[pd.Series, float]]:
        """
        Find matching foods in TKPI database
        
        Args:
            food_name: Name of food to match
            threshold: Minimum similarity score (0-1)
            top_k: Number of top matches to return
            
        Returns:
            List of (row, score) tuples, sorted by score descending
        """
        
        if self.df_tkpi is None or len(self.df_tkpi) == 0:
            return []
        
        # Normalize query
        query_normalized = self._normalize_name(food_name)
        
        # Calculate scores for all items
        matches = []
        
        for idx, row in self.df_tkpi.iterrows():
            if 'nama_normalized' in row:
                target = row['nama_normalized']
            elif 'nama_pangan' in row:
                target = self._normalize_name(row['nama_pangan'])
            else:
                continue
            
            score = self._similarity_score(query_normalized, target)
            
            if score >= threshold:
                matches.append((row, score))
        
        # Sort by score descending
        matches.sort(key=lambda x: x[1], reverse=True)
        
        return matches[:top_k]
    
    def get_nutrition(
        self, 
        food_name: str,
        threshold: float = 0.6
    ) -> Optional[Dict]:
        """
        Get nutrition data from TKPI for a food name
        
        Args:
            food_name: Name of food (from Food-101 prediction)
            threshold: Minimum match confidence
            
        Returns:
            Nutrition dict with source='TKPI' or None if no match
        """
        
        matches = self.find_match(food_name, threshold=threshold, top_k=1)
        
        if not matches:
            return None
        
        row, confidence = matches[0]
        
        # Extract nutrition data
        nutrition = {
            'source': 'TKPI',
            'source_name': 'Indonesian Food Composition Database',
            'confidence': round(confidence, 3),
            'matched_name': row.get('nama_display', row.get('food_name_original', food_name)),
            'food_id': row.get('food_id', ''),
            
            # Macronutrients
            'calories': self._get_value(row, ['energy_kcal', 'energi_kkal']),
            'protein': self._get_value(row, ['protein_g', 'protein']),
            'carbohydrates': self._get_value(row, ['carbohydrate_g', 'karbohidrat_g']),
            'fat': self._get_value(row, ['fat_g', 'lemak_g']),
            'fiber': self._get_value(row, ['fiber_g', 'serat_g']),
            
            # Minerals
            'calcium': self._get_value(row, ['calcium_mg', 'kalsium_mg']),
            'iron': self._get_value(row, ['iron_mg', 'zat_besi_mg']),
            'zinc': self._get_value(row, ['zinc_mg', 'seng_mg']),
            'phosphorus': self._get_value(row, ['phosphorus_mg', 'fosfor_mg']),
            'sodium': self._get_value(row, ['sodium_mg', 'natrium_mg']),
            'potassium': self._get_value(row, ['potassium_mg', 'kalium_mg']),
            'magnesium': self._get_value(row, ['magnesium_mg']),
            
            # Vitamins
            'vitamin_a': self._get_value(row, ['retinol_mcg', 'vitamin_a_mcg']),
            'vitamin_c': self._get_value(row, ['vitamin_c_mg', 'ascorbic_acid_mg']),
            'vitamin_b1': self._get_value(row, ['vitamin_b1_mg', 'thiamin_mg', 'tiamin_mg']),
            'vitamin_b2': self._get_value(row, ['vitamin_b2_mg', 'riboflavin_mg']),
            'vitamin_b6': self._get_value(row, ['vitamin_b6_mg']),
            'vitamin_b12': self._get_value(row, ['vitamin_b12_mcg']),
            'niacin': self._get_value(row, ['niacin_mg', 'niasin_mg']),
            
            # Additional
            'water': self._get_value(row, ['water_g', 'air_g']),
            'ash': self._get_value(row, ['ash_g', 'abu_g']),
            'sugars': self._get_value(row, ['sugars_total_g']),
            'saturated_fat': self._get_value(row, ['saturated_fat_g']),
            'cholesterol': self._get_value(row, ['cholesterol_mg']),
        }
        
        # Clean None values
        nutrition = {k: v for k, v in nutrition.items() if v is not None}
        
        return nutrition
    
    def _get_value(self, row: pd.Series, columns: List[str]) -> Optional[float]:
        """Get value from row, trying multiple column names"""
        
        for col in columns:
            if col in row and pd.notna(row[col]):
                try:
                    return float(row[col])
                except (ValueError, TypeError):
                    continue
        
        return None
    
    def get_alternatives(
        self, 
        food_name: str,
        threshold: float = 0.5,
        top_k: int = 3
    ) -> List[Dict]:
        """
        Get alternative food matches from TKPI
        
        Args:
            food_name: Name of food
            threshold: Minimum match confidence
            top_k: Number of alternatives
            
        Returns:
            List of alternative food dicts
        """
        
        matches = self.find_match(food_name, threshold=threshold, top_k=top_k)
        
        alternatives = []
        
        for row, confidence in matches:
            alt = {
                'name': row.get('nama_display', row.get('food_name_original', '')),
                'confidence': round(confidence, 3),
                'source': 'TKPI',
                'calories': self._get_value(row, ['energy_kcal', 'energi_kkal']),
            }
            alternatives.append(alt)
        
        return alternatives


# Global instance
_matcher = None

def get_tkpi_matcher() -> TKPIMatcher:
    """Get singleton TKPI matcher instance"""
    global _matcher
    
    if _matcher is None:
        _matcher = TKPIMatcher()
    
    return _matcher


if __name__ == "__main__":
    # Test matcher
    logging.basicConfig(level=logging.INFO)
    
    matcher = TKPIMatcher()
    
    # Test queries
    test_foods = [
        "nasi goreng",
        "rendang",
        "gado gado",
        "sate",
        "fried rice",
        "rice",
        "chicken"
    ]
    
    print("\n" + "="*60)
    print("TKPI Matcher Test")
    print("="*60)
    
    for food in test_foods:
        print(f"\nQuery: {food}")
        
        # Get nutrition
        nutrition = matcher.get_nutrition(food, threshold=0.5)
        
        if nutrition:
            print(f"  ✓ Match: {nutrition['matched_name']}")
            print(f"    Confidence: {nutrition['confidence']}")
            print(f"    Calories: {nutrition.get('calories', 'N/A')} kcal")
            print(f"    Protein: {nutrition.get('protein', 'N/A')} g")
        else:
            print(f"  ✗ No match found")
        
        # Get alternatives
        alternatives = matcher.get_alternatives(food, threshold=0.4, top_k=3)
        if alternatives:
            print(f"  Alternatives:")
            for alt in alternatives:
                print(f"    - {alt['name']} ({alt['confidence']})")
