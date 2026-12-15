"""
Upload only the model file with retry
"""
from huggingface_hub import HfApi
from pathlib import Path
import time
import os

# Configuration - SET YOUR TOKEN AS ENVIRONMENT VARIABLE
HF_TOKEN = os.getenv("HF_TOKEN", "YOUR_TOKEN_HERE")
REPO_NAME = "decoisme/nutrio-food-model"

print("Uploading model_foodseg(1).pth to Hugging Face...")
print("Size: 14.35 MB")
print("This may take 2-5 minutes...")

api = HfApi(token=HF_TOKEN)
model_path = Path("models/model_foodseg(1).pth")

# Try upload with retries
max_retries = 3
for attempt in range(max_retries):
    try:
        print(f"\nAttempt {attempt + 1}/{max_retries}...")
        
        api.upload_file(
            path_or_fileobj=str(model_path),
            path_in_repo="model_foodseg(1).pth",
            repo_id=REPO_NAME,
            repo_type="model",
            commit_message=f"Upload model (attempt {attempt + 1})"
        )
        
        print("\n✅ SUCCESS! Model uploaded!")
        print(f"URL: https://huggingface.co/{REPO_NAME}")
        break
        
    except Exception as e:
        print(f"❌ Failed: {e}")
        if attempt < max_retries - 1:
            wait_time = (attempt + 1) * 5
            print(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)
        else:
            print("\n❌ All attempts failed!")
            print("\nManual upload option:")
            print(f"1. Go to: https://huggingface.co/{REPO_NAME}/tree/main")
            print(f"2. Click 'Add file' → 'Upload files'")
            print(f"3. Upload: {model_path.absolute()}")
