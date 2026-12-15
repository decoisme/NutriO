"""
TKPI Database Setup
Downloads and tests TKPI nutrition database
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


def main():
    """Setup TKPI database"""
    
    script_dir = Path(__file__).parent
    backend_dir = script_dir.parent
    
    logger.info("="*60)
    logger.info("NutriO - TKPI Database Setup")
    logger.info("="*60)
    logger.info(f"Backend directory: {backend_dir}")
    
    # Step 1: Download TKPI database
    success = run_command(
        description='Downloading TKPI Database',
        command=[sys.executable, 'scripts/download_tkpi.py'],
        cwd=backend_dir
    )
    
    if not success:
        logger.error("\nSetup failed - could not download TKPI database")
        return
    
    # Step 2: Test TKPI matcher
    success = run_command(
        description='Testing TKPI Matcher',
        command=[sys.executable, 'tkpi_matcher.py'],
        cwd=backend_dir
    )
    
    if not success:
        logger.error("\nSetup failed - TKPI matcher test failed")
        return
    
    # Summary
    logger.info("\n" + "="*60)
    logger.info("✓ TKPI Setup Complete!")
    logger.info("="*60)
    logger.info("\n✓ TKPI Database Ready")
    logger.info("  - backend/data/nutrition_repository.csv")
    logger.info("  - 1,380 foods (TKPI + MyFCD)")
    
    logger.info("\n" + "="*60)
    logger.info("Next Steps:")
    logger.info("="*60)
    logger.info("1. Test API: uvicorn main:app --reload")
    logger.info("2. Try prediction with Indonesian food image")
    logger.info("3. Add your new trained model to backend/models/")
    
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
