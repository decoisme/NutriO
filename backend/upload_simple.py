"""
Simple upload to Hugging Face using API
"""
from huggingface_hub import HfApi
from pathlib import Path
import os

# Configuration - SET YOUR TOKEN AS ENVIRONMENT VARIABLE
HF_TOKEN = os.getenv("HF_TOKEN", "YOUR_TOKEN_HERE")
USERNAME = "decoisme"  # Your HF username
REPO_NAME = f"{USERNAME}/nutrio-food-model"

print("=" * 60)
print("Uploading to Hugging Face")
print("=" * 60)

# Initialize API
api = HfApi(token=HF_TOKEN)

# Create repository
print(f"\n1. Creating repository: {REPO_NAME}")
try:
    api.create_repo(repo_id=REPO_NAME, repo_type="model", exist_ok=True)
    print(f"✅ Repository ready: https://huggingface.co/{REPO_NAME}")
except Exception as e:
    print(f"Note: {e}")

# Files to upload
models_dir = Path("models")
files = [
    models_dir / "model_foodseg(1).pth",
    models_dir / "nutrition_db.json"
]

# Upload each file
print("\n2. Uploading files...")
for file_path in files:
    if not file_path.exists():
        print(f"❌ {file_path.name} not found!")
        continue
    
    size_mb = file_path.stat().st_size / 1024 / 1024
    print(f"\nUploading {file_path.name} ({size_mb:.2f} MB)...")
    
    try:
        api.upload_file(
            path_or_fileobj=str(file_path),
            path_in_repo=file_path.name,
            repo_id=REPO_NAME,
            repo_type="model",
        )
        print(f"✅ Uploaded {file_path.name}")
    except Exception as e:
        print(f"❌ Failed: {e}")

print("\n" + "=" * 60)
print("✅ Upload Complete!")
print("=" * 60)
print(f"\nModel URL: https://huggingface.co/{REPO_NAME}")
print(f"\nNext: Set environment variable in Render:")
print(f"  HF_MODEL_REPO = {REPO_NAME}")
