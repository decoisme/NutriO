"""
Upload new model (model_foodseg2.pth) to Hugging Face Hub
"""

from huggingface_hub import HfApi, login
from pathlib import Path
import os

# Your HF token (get from https://huggingface.co/settings/tokens)
HF_TOKEN = "YOUR_TOKEN_HERE"  # Replace with your token

# Configuration
REPO_ID = "decoisme/nutrio-food-model"
MODEL_PATH = Path(__file__).parent / "models" / "model_foodseg2.pth"

def upload_model():
    """Upload model to Hugging Face"""
    print("=" * 60)
    print("Uploading New Model to Hugging Face Hub")
    print("=" * 60)
    print()
    
    # Login
    print("1. Logging in to Hugging Face...")
    login(token=HF_TOKEN)
    print("   ✓ Logged in")
    print()
    
    # Check file
    if not MODEL_PATH.exists():
        print(f"   ✗ Model file not found: {MODEL_PATH}")
        return False
    
    file_size_mb = MODEL_PATH.stat().st_size / (1024 * 1024)
    print(f"2. Model file: {MODEL_PATH.name}")
    print(f"   Size: {file_size_mb:.2f} MB")
    print()
    
    # Upload
    print("3. Uploading to Hugging Face...")
    print(f"   Repo: {REPO_ID}")
    print(f"   This may take 1-2 minutes...")
    print()
    
    api = HfApi()
    
    try:
        api.upload_file(
            path_or_fileobj=str(MODEL_PATH),
            path_in_repo="model_foodseg2.pth",
            repo_id=REPO_ID,
            repo_type="model",
        )
        
        print("   ✓ Upload successful!")
        print()
        print("=" * 60)
        print("Model uploaded successfully!")
        print("=" * 60)
        print()
        print(f"Model URL: https://huggingface.co/{REPO_ID}")
        print(f"File: model_foodseg2.pth")
        print()
        print("Backend will automatically use this new model!")
        print()
        return True
        
    except Exception as e:
        print(f"   ✗ Upload failed: {e}")
        return False

if __name__ == "__main__":
    success = upload_model()
    
    if success:
        print("Next steps:")
        print("1. Backend will auto-detect model_foodseg2.pth")
        print("2. If deploying, restart Render service")
        print("3. Test prediction with new model")
    else:
        print("Upload failed. Please check error and try again.")
