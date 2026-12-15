"""
Download TKPI nutrition dataset from food-nutrition repository
"""

import requests
import pandas as pd
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# URLs
TKPI_CSV_URL = "https://raw.githubusercontent.com/intanypurbasari/food-nutrition/main/data_processed/nutrition_repository_imputed.csv"
TKPI_ENRICHED_URL = "https://raw.githubusercontent.com/intanypurbasari/food-nutrition/main/data_processed/tkpi_enriched.csv"

def download_dataset():
    """Download TKPI nutrition dataset"""
    
    data_dir = Path(__file__).parent.parent / "data"
    data_dir.mkdir(exist_ok=True)
    
    datasets = {
        "nutrition_repository.csv": TKPI_CSV_URL,
        "tkpi_enriched.csv": TKPI_ENRICHED_URL
    }
    
    for filename, url in datasets.items():
        output_path = data_dir / filename
        
        logger.info(f"Downloading {filename}...")
        
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Save raw content
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
            # Validate CSV
            df = pd.read_csv(output_path)
            logger.info(f"✓ Downloaded {filename}: {len(df)} rows")
            
            # Show sample
            if 'nama_pangan' in df.columns:
                logger.info(f"  Sample foods: {df['nama_pangan'].head(3).tolist()}")
            
        except Exception as e:
            logger.error(f"✗ Failed to download {filename}: {e}")
            continue
    
    logger.info("\nDataset download complete!")
    logger.info(f"Files saved to: {data_dir}")

if __name__ == "__main__":
    download_dataset()
