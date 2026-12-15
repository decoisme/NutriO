"""
Google Images Scraper for Indonesian Foods
Scrapes images for top Indonesian foods from TKPI database
"""

import pandas as pd
from pathlib import Path
import logging
from typing import List, Dict
import time
import json

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Top Indonesian foods to scrape (prioritized by popularity and relevance)
INDONESIAN_FOODS = [
    # Rice dishes
    {"name": "nasi goreng", "english": "fried rice", "max_images": 200},
    {"name": "nasi uduk", "english": "coconut rice", "max_images": 150},
    {"name": "nasi kuning", "english": "yellow rice", "max_images": 150},
    {"name": "nasi putih", "english": "white rice", "max_images": 100},
    
    # Meat dishes
    {"name": "rendang", "english": "beef rendang", "max_images": 200},
    {"name": "sate ayam", "english": "chicken satay", "max_images": 200},
    {"name": "sate kambing", "english": "lamb satay", "max_images": 150},
    {"name": "ayam goreng", "english": "fried chicken", "max_images": 200},
    {"name": "ayam bakar", "english": "grilled chicken", "max_images": 150},
    {"name": "bebek goreng", "english": "fried duck", "max_images": 150},
    
    # Vegetable dishes
    {"name": "gado gado", "english": "vegetable salad with peanut sauce", "max_images": 200},
    {"name": "sayur asem", "english": "tamarind vegetable soup", "max_images": 150},
    {"name": "sayur lodeh", "english": "vegetable coconut soup", "max_images": 150},
    {"name": "cap cay", "english": "stir fried vegetables", "max_images": 150},
    {"name": "tumis kangkung", "english": "water spinach stir fry", "max_images": 150},
    
    # Noodles
    {"name": "mie goreng", "english": "fried noodles", "max_images": 200},
    {"name": "mie ayam", "english": "chicken noodles", "max_images": 150},
    {"name": "bakso", "english": "meatball soup", "max_images": 200},
    {"name": "soto ayam", "english": "chicken soup", "max_images": 200},
    
    # Fried foods
    {"name": "tempe goreng", "english": "fried tempeh", "max_images": 150},
    {"name": "tahu goreng", "english": "fried tofu", "max_images": 150},
    {"name": "perkedel", "english": "potato fritters", "max_images": 150},
    {"name": "bakwan jagung", "english": "corn fritters", "max_images": 150},
    
    # Soup/curry
    {"name": "gulai", "english": "curry", "max_images": 150},
    {"name": "rawon", "english": "beef black soup", "max_images": 150},
    {"name": "soto betawi", "english": "betawi soup", "max_images": 150},
    
    # Snacks
    {"name": "pisang goreng", "english": "fried banana", "max_images": 150},
    {"name": "lumpia", "english": "spring rolls", "max_images": 150},
    {"name": "martabak", "english": "stuffed pancake", "max_images": 150},
    {"name": "pempek", "english": "fish cake", "max_images": 150},
]


def scrape_with_icrawler(food: Dict, output_dir: Path):
    """
    Scrape images using icrawler (Google Images)
    
    Args:
        food: Dict with 'name', 'english', 'max_images'
        output_dir: Output directory for images
    """
    try:
        from icrawler.builtin import GoogleImageCrawler
        
        food_name = food['name']
        max_images = food['max_images']
        
        # Create food-specific directory
        food_dir = output_dir / food_name.replace(' ', '_')
        food_dir.mkdir(parents=True, exist_ok=True)
        
        # Skip if already has enough images
        existing_images = list(food_dir.glob('*.jpg')) + list(food_dir.glob('*.png'))
        if len(existing_images) >= max_images * 0.8:
            logger.info(f"✓ {food_name}: Already has {len(existing_images)} images, skipping")
            return
        
        logger.info(f"Scraping {food_name} ({max_images} images)...")
        
        # Search keywords
        keywords = [
            f"{food_name} makanan",  # Indonesian
            f"{food['english']} indonesian food",  # English
        ]
        
        for keyword in keywords:
            try:
                crawler = GoogleImageCrawler(
                    storage={'root_dir': str(food_dir)},
                    downloader_threads=4,
                    log_level=logging.WARNING
                )
                
                # Crawl
                crawler.crawl(
                    keyword=keyword,
                    max_num=max_images // 2,  # Split between keywords
                    min_size=(200, 200),  # Minimum image size
                    max_size=None,
                    file_idx_offset='auto'
                )
                
                # Delay between keywords
                time.sleep(2)
                
            except Exception as e:
                logger.warning(f"  Warning for keyword '{keyword}': {e}")
                continue
        
        # Count final images
        final_images = list(food_dir.glob('*.jpg')) + list(food_dir.glob('*.png'))
        logger.info(f"✓ {food_name}: Downloaded {len(final_images)} images")
        
    except Exception as e:
        logger.error(f"✗ Failed to scrape {food['name']}: {e}")


def scrape_from_tkpi_data(data_dir: Path, output_dir: Path, top_n: int = 30):
    """
    Scrape images for top N foods from TKPI database
    
    Args:
        data_dir: Path to data directory with TKPI CSV
        output_dir: Output directory for scraped images
        top_n: Number of top foods to scrape
    """
    try:
        # Load TKPI data
        tkpi_path = data_dir / "nutrition_repository.csv"
        
        if not tkpi_path.exists():
            logger.error(f"TKPI data not found at {tkpi_path}")
            return
        
        df = pd.read_csv(tkpi_path)
        
        # Filter TKPI only
        df_tkpi = df[df['source'] == 'TKPI']
        
        logger.info(f"Loaded {len(df_tkpi)} TKPI foods")
        
        # Extract foods (simplified names, common Indonesian dishes)
        # This requires manual curation for best results
        logger.info(f"Using predefined list of {len(INDONESIAN_FOODS)} popular Indonesian foods")
        
    except Exception as e:
        logger.error(f"Error loading TKPI data: {e}")


def clean_downloaded_images(dataset_dir: Path):
    """
    Clean and validate downloaded images
    
    Args:
        dataset_dir: Directory containing scraped images
    """
    from PIL import Image
    import os
    
    logger.info("Cleaning downloaded images...")
    
    total_removed = 0
    
    for food_dir in dataset_dir.iterdir():
        if not food_dir.is_dir():
            continue
        
        images = list(food_dir.glob('*.jpg')) + list(food_dir.glob('*.png'))
        
        for img_path in images:
            try:
                # Try to open and verify image
                with Image.open(img_path) as img:
                    img.verify()
                
                # Check size
                with Image.open(img_path) as img:
                    width, height = img.size
                    
                    # Remove too small images
                    if width < 200 or height < 200:
                        img_path.unlink()
                        total_removed += 1
                        continue
                    
                    # Remove too large images (potential errors)
                    if width > 5000 or height > 5000:
                        img_path.unlink()
                        total_removed += 1
                        continue
                
            except Exception as e:
                # Remove corrupted images
                logger.warning(f"Removing corrupted image: {img_path.name}")
                img_path.unlink()
                total_removed += 1
    
    logger.info(f"✓ Cleaned {total_removed} invalid images")


def generate_dataset_summary(dataset_dir: Path, output_path: Path):
    """
    Generate summary JSON of scraped dataset
    
    Args:
        dataset_dir: Directory containing scraped images
        output_path: Path to save summary JSON
    """
    summary = {
        "total_classes": 0,
        "total_images": 0,
        "classes": []
    }
    
    for food_dir in sorted(dataset_dir.iterdir()):
        if not food_dir.is_dir():
            continue
        
        images = list(food_dir.glob('*.jpg')) + list(food_dir.glob('*.png'))
        
        if len(images) > 0:
            summary["classes"].append({
                "name": food_dir.name,
                "image_count": len(images)
            })
            summary["total_images"] += len(images)
    
    summary["total_classes"] = len(summary["classes"])
    
    # Save JSON
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    
    logger.info(f"\nDataset Summary:")
    logger.info(f"  Total classes: {summary['total_classes']}")
    logger.info(f"  Total images: {summary['total_images']}")
    logger.info(f"  Saved to: {output_path}")


def main():
    """Main scraping pipeline"""
    
    # Paths
    script_dir = Path(__file__).parent
    backend_dir = script_dir.parent
    data_dir = backend_dir / "data"
    dataset_dir = backend_dir / "dataset" / "indonesian_foods"
    
    dataset_dir.mkdir(parents=True, exist_ok=True)
    
    logger.info("="*60)
    logger.info("Indonesian Food Image Scraper")
    logger.info("="*60)
    logger.info(f"Output directory: {dataset_dir}")
    logger.info(f"Total foods to scrape: {len(INDONESIAN_FOODS)}")
    
    # Check if icrawler is installed
    try:
        import icrawler
    except ImportError:
        logger.error("icrawler not installed!")
        logger.error("Install with: pip install icrawler")
        return
    
    # Scrape images
    logger.info("\nStarting image scraping...")
    
    for i, food in enumerate(INDONESIAN_FOODS, 1):
        logger.info(f"\n[{i}/{len(INDONESIAN_FOODS)}] Processing: {food['name']}")
        
        try:
            scrape_with_icrawler(food, dataset_dir)
            
            # Delay between foods
            time.sleep(1)
            
        except KeyboardInterrupt:
            logger.info("\nScraping interrupted by user")
            break
        except Exception as e:
            logger.error(f"Error scraping {food['name']}: {e}")
            continue
    
    # Clean images
    logger.info("\n" + "="*60)
    clean_downloaded_images(dataset_dir)
    
    # Generate summary
    summary_path = dataset_dir.parent / "dataset_summary.json"
    generate_dataset_summary(dataset_dir, summary_path)
    
    logger.info("\n" + "="*60)
    logger.info("✓ Scraping complete!")
    logger.info(f"Images saved to: {dataset_dir}")
    logger.info(f"Summary saved to: {summary_path}")


if __name__ == "__main__":
    main()
