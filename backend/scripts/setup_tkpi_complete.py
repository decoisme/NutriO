"""
Complete TKPI Integration Setup
Runs all steps: download data, test matcher, scrape images, train model
"""

import subprocess
import sys
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)


def run_command(description: str, command: list, cwd: Path = None):
    """Run a command and handle errors"""
    logger.info(f"\n{'='*60}")
    logger.info(f"{description}")
    logger.info(f"{'='*60}")
    
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True
        )
        
        logger.info(result.stdout)
        
        if result.stderr:
            logger.warning(result.stderr)
        
        logger.info(f"✓ {description} complete!")
        return True
        
    except subprocess.CalledProcessError as e:
        logger.error(f"✗ {description} failed!")
        logger.error(e.stdout)
        logger.error(e.stderr)
        return False
    except Exception as e:
        logger.error(f"✗ {description} error: {e}")
        return False


def check_dependencies():
    """Check if required packages are installed"""
    logger.info("\nChecking dependencies...")
    
    required = [
        'torch',
        'torchvision',
        'pandas',
        'requests',
        'httpx',
        'fastapi',
        'uvicorn',
        'python-dotenv',
        'pillow'
    ]
    
    optional = [
        'icrawler'  # For image scraping
    ]
    
    missing = []
    
    for package in required:
        try:
            __import__(package)
            logger.info(f"  ✓ {package}")
        except ImportError:
            logger.warning(f"  ✗ {package} (required)")
            missing.append(package)
    
    for package in optional:
        try:
            __import__(package)
            logger.info(f"  ✓ {package}")
        except ImportError:
            logger.warning(f"  ⚠ {package} (optional, needed for scraping)")
    
    if missing:
        logger.error(f"\nMissing required packages: {', '.join(missing)}")
        logger.error("Install with: pip install -r requirements.txt")
        return False
    
    logger.info("\n✓ All required dependencies installed")
    return True


def main():
    """Main setup pipeline"""
    
    script_dir = Path(__file__).parent
    backend_dir = script_dir.parent
    
    logger.info("="*60)
    logger.info("NutriO - TKPI Integration Complete Setup")
    logger.info("="*60)
    logger.info(f"Backend directory: {backend_dir}")
    
    # Check dependencies
    if not check_dependencies():
        logger.error("\nSetup aborted due to missing dependencies")
        return
    
    # Menu
    logger.info("\n" + "="*60)
    logger.info("Setup Options:")
    logger.info("="*60)
    logger.info("1. Quick Setup (data + matcher test)")
    logger.info("2. Full Setup (data + matcher + scraping)")
    logger.info("3. Complete Setup (data + matcher + scraping + training)")
    logger.info("4. Data Only (download TKPI database)")
    logger.info("5. Scraping Only (download Indonesian food images)")
    logger.info("6. Training Only (train hybrid model)")
    logger.info("0. Exit")
    
    choice = input("\nSelect option (1-6, 0 to exit): ").strip()
    
    if choice == '0':
        logger.info("Exiting...")
        return
    
    # Execute based on choice
    steps = []
    
    if choice in ['1', '2', '3', '4']:
        steps.append({
            'description': 'Step 1: Download TKPI Database',
            'command': [sys.executable, 'scripts/download_tkpi.py']
        })
        
        steps.append({
            'description': 'Step 2: Test TKPI Matcher',
            'command': [sys.executable, 'tkpi_matcher.py']
        })
    
    if choice in ['2', '3', '5']:
        steps.append({
            'description': 'Step 3: Scrape Indonesian Food Images',
            'command': [sys.executable, 'scripts/scrape_indonesian_foods.py']
        })
    
    if choice in ['3', '6']:
        steps.append({
            'description': 'Step 4: Train Hybrid Model',
            'command': [sys.executable, 'scripts/train_hybrid_model.py']
        })
    
    if not steps:
        logger.error("Invalid option selected")
        return
    
    # Execute steps
    logger.info(f"\n{'='*60}")
    logger.info(f"Starting setup with {len(steps)} steps")
    logger.info(f"{'='*60}")
    
    for i, step in enumerate(steps, 1):
        logger.info(f"\n[{i}/{len(steps)}] {step['description']}")
        
        success = run_command(
            description=step['description'],
            command=step['command'],
            cwd=backend_dir
        )
        
        if not success:
            logger.error(f"\nSetup failed at step {i}")
            logger.error("Check logs above for details")
            return
    
    # Summary
    logger.info("\n" + "="*60)
    logger.info("✓ Setup Complete!")
    logger.info("="*60)
    
    if choice in ['1', '2', '3', '4']:
        logger.info("\n✓ TKPI Database Ready")
        logger.info("  - backend/data/nutrition_repository.csv")
        logger.info("  - 1,380 foods (TKPI + MyFCD)")
    
    if choice in ['2', '3', '5']:
        logger.info("\n✓ Indonesian Food Images Ready")
        logger.info("  - backend/dataset/indonesian_foods/")
        logger.info("  - Check backend/dataset/dataset_summary.json for stats")
    
    if choice in ['3', '6']:
        logger.info("\n✓ Hybrid Model Trained")
        logger.info("  - backend/models/hybrid_food_classifier_best.pth")
        logger.info("  - backend/models/hybrid_class_names.json")
    
    logger.info("\n" + "="*60)
    logger.info("Next Steps:")
    logger.info("="*60)
    
    if choice == '1':
        logger.info("1. Test API: uvicorn main:app --reload")
        logger.info("2. Try prediction with Indonesian food image")
        logger.info("3. Run option 2 to scrape images")
    
    elif choice == '2':
        logger.info("1. Check dataset_summary.json for image counts")
        logger.info("2. Run option 3 to train hybrid model")
    
    elif choice in ['3', '6']:
        logger.info("1. Update main.py to load hybrid model")
        logger.info("2. Test API with Indonesian food images")
        logger.info("3. Deploy to Hugging Face Spaces")
        logger.info("4. See TKPI_INTEGRATION_GUIDE.md for details")
    
    logger.info("\nFor full documentation, see:")
    logger.info("  backend/TKPI_INTEGRATION_GUIDE.md")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("\n\nSetup interrupted by user")
    except Exception as e:
        logger.error(f"\nSetup error: {e}")
        raise
