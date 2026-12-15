"""
Upload model to Hugging Face Hub
Run this locally: python upload_model_to_hf.py
"""
from huggingface_hub import HfApi, login
from pathlib import Path
import os

def upload_model():
    print("=" * 60)
    print("Upload Model to Hugging Face Hub")
    print("=" * 60)
    
    # Login
    print("\n1. Login to Hugging Face")
    print("Get your token from: https://huggingface.co/settings/tokens")
    token = input("Paste your HF token: ").strip()
    
    if not token:
        print("❌ Token required!")
        return
    
    login(token=token)
    print("✅ Logged in!")
    
    # Repository name
    print("\n2. Repository Setup")
    username = input("Your HF username: ").strip()
    repo_name = f"{username}/nutrio-food-model"
    print(f"Will create repo: {repo_name}")
    
    # Files to upload
    models_dir = Path(__file__).parent / "models"
    files = [
        models_dir / "model_foodseg(1).pth",
        models_dir / "nutrition_db.json"
    ]
    
    # Check files exist
    print("\n3. Checking files...")
    for f in files:
        if f.exists():
            size = f.stat().st_size / 1024 / 1024
            print(f"✅ {f.name} ({size:.2f} MB)")
        else:
            print(f"❌ {f.name} NOT FOUND!")
            return
    
    # Upload
    print("\n4. Uploading to Hugging Face...")
    api = HfApi()
    
    # Create repo
    try:
        api.create_repo(repo_id=repo_name, repo_type="model", exist_ok=True)
        print(f"✅ Created repo: {repo_name}")
    except Exception as e:
        print(f"⚠️  Repo may already exist: {e}")
    
    # Upload files
    for f in files:
        print(f"\nUploading {f.name}...")
        api.upload_file(
            path_or_fileobj=str(f),
            path_in_repo=f.name,
            repo_id=repo_name,
            repo_type="model",
        )
        print(f"✅ Uploaded {f.name}")
    
    print("\n" + "=" * 60)
    print("✅ Upload Complete!")
    print("=" * 60)
    print(f"\nYour model is at: https://huggingface.co/{repo_name}")
    print(f"\nNext steps:")
    print(f"1. Set environment variable in Render:")
    print(f"   HF_MODEL_REPO = {repo_name}")
    print(f"2. Redeploy service")

if __name__ == "__main__":
    upload_model()
