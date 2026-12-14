"""
Download model files from GitHub Release on server startup
"""
import os
import requests
import sys

GITHUB_RELEASE_URL = "https://github.com/decoisme/NutriO/releases/download/v1.0.0"
MODEL_FILES = {
    "food_classifier.pth": f"{GITHUB_RELEASE_URL}/food_classifier.pth",
    "class_names.json": f"{GITHUB_RELEASE_URL}/class_names.json"
}
MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")

def download_file(url, destination):
    """Download file with progress and retry"""
    print(f"📥 Downloading {os.path.basename(destination)}...")
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            print(f"  Attempt {attempt + 1}/{max_retries}")
            response = requests.get(url, stream=True, timeout=600)  # 10 min timeout
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0
            
            with open(destination, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total_size > 0:
                            progress = (downloaded / total_size) * 100
                            if downloaded % (1024 * 1024 * 10) == 0:  # Print every 10MB
                                print(f"  Progress: {progress:.1f}% ({downloaded / (1024*1024):.1f} MB / {total_size / (1024*1024):.1f} MB)")
            
            # Verify file size
            actual_size = os.path.getsize(destination)
            if total_size > 0 and actual_size != total_size:
                print(f"⚠️ File size mismatch: expected {total_size}, got {actual_size}")
                if attempt < max_retries - 1:
                    continue
                return False
            
            print(f"✅ Downloaded {os.path.basename(destination)} ({actual_size / (1024*1024):.1f} MB)")
            return True
            
        except Exception as e:
            print(f"❌ Error downloading (attempt {attempt + 1}): {e}")
            if attempt < max_retries - 1:
                print(f"  Retrying in 5 seconds...")
                import time
                time.sleep(5)
            else:
                return False
    
    return False

def main():
    """Download all model files if they don't exist"""
    # Create models directory if it doesn't exist
    os.makedirs(MODELS_DIR, exist_ok=True)
    
    all_success = True
    for filename, url in MODEL_FILES.items():
        filepath = os.path.join(MODELS_DIR, filename)
        
        # Skip if file already exists
        if os.path.exists(filepath):
            file_size = os.path.getsize(filepath) / (1024 * 1024)  # MB
            print(f"✅ {filename} already exists ({file_size:.1f} MB)")
            continue
        
        # Download file
        if not download_file(url, filepath):
            all_success = False
    
    if all_success:
        print("\n🎉 All model files ready!")
        return 0
    else:
        print("\n⚠️ Some files failed to download")
        return 1

if __name__ == "__main__":
    sys.exit(main())
