"""
Download model from external storage on startup
Options: Google Drive, Hugging Face Hub, Dropbox, S3
"""
import requests
from pathlib import Path
import os

def download_from_google_drive(file_id, destination):
    """
    Download model from Google Drive
    
    Steps to get file_id:
    1. Upload model to Google Drive
    2. Right-click → Share → Get link
    3. Extract ID from: https://drive.google.com/file/d/FILE_ID/view
    """
    URL = "https://drive.google.com/uc?export=download"
    
    session = requests.Session()
    response = session.get(URL, params={'id': file_id}, stream=True)
    
    # Handle large file confirmation
    for key, value in response.cookies.items():
        if key.startswith('download_warning'):
            response = session.get(URL, params={'id': file_id, 'confirm': value}, stream=True)
    
    # Download
    with open(destination, 'wb') as f:
        for chunk in response.iter_content(chunk_size=32768):
            if chunk:
                f.write(chunk)

def download_from_huggingface(repo_id, filename, destination):
    """
    Download from Hugging Face Hub
    
    Steps:
    1. Create account on huggingface.co
    2. Create new model repo
    3. Upload model: huggingface-cli upload
    4. Use repo_id here
    """
    from huggingface_hub import hf_hub_download
    
    hf_hub_download(
        repo_id=repo_id,
        filename=filename,
        local_dir=destination.parent,
        local_dir_use_symlinks=False
    )

def download_from_url(url, destination):
    """
    Simple download from direct URL
    """
    print(f"Downloading from: {url}")
    
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    with open(destination, 'wb') as f:
        downloaded = 0
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    progress = (downloaded / total_size) * 100
                    print(f"\rProgress: {progress:.1f}%", end='')
    
    print("\n✓ Download complete!")

def main():
    """
    Download model based on environment variable
    """
    models_dir = Path(__file__).parent / "models"
    models_dir.mkdir(exist_ok=True)
    
    model_path = models_dir / "model_food36_best.pth"
    
    # Check if model already exists
    if model_path.exists():
        print(f"✓ Model already exists: {model_path}")
        return
    
    print("Model not found. Downloading...")
    
    # Method 1: From environment variable URL
    model_url = os.getenv('MODEL_DOWNLOAD_URL')
    if model_url:
        download_from_url(model_url, model_path)
        return
    
    # Method 2: From Google Drive
    gdrive_id = os.getenv('GDRIVE_MODEL_ID')
    if gdrive_id:
        print("Downloading from Google Drive...")
        download_from_google_drive(gdrive_id, model_path)
        return
    
    # Method 3: From Hugging Face
    hf_repo = os.getenv('HF_MODEL_REPO')
    if hf_repo:
        print("Downloading from Hugging Face...")
        download_from_huggingface(hf_repo, "model.pth", model_path)
        return
    
    print("⚠ No model source configured!")
    print("Set one of these environment variables:")
    print("  - MODEL_DOWNLOAD_URL")
    print("  - GDRIVE_MODEL_ID")
    print("  - HF_MODEL_REPO")

if __name__ == "__main__":
    main()
