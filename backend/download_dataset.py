"""
Download and prepare Food-101 dataset
"""
import requests
import tarfile
import os
from pathlib import Path
from tqdm import tqdm

def download_file(url, destination):
    """Download file with progress bar"""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    with open(destination, 'wb') as file, tqdm(
        desc=destination.name,
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024,
    ) as pbar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            pbar.update(size)

def main():
    # Setup paths
    data_dir = Path(__file__).parent.parent / "data"
    data_dir.mkdir(exist_ok=True)
    
    dataset_url = "http://data.vision.ee.ethz.ch/cvl/food-101.tar.gz"
    tar_file = data_dir / "food-101.tar.gz"
    
    print("=" * 60)
    print("Food-101 Dataset Downloader")
    print("=" * 60)
    
    # Download
    if tar_file.exists():
        print(f"✓ File already exists: {tar_file}")
        response = input("Re-download? (y/n): ")
        if response.lower() != 'y':
            print("Skipping download...")
        else:
            print(f"\nDownloading from: {dataset_url}")
            print(f"Size: ~4.65 GB")
            print(f"Destination: {tar_file}")
            download_file(dataset_url, tar_file)
    else:
        print(f"\nDownloading from: {dataset_url}")
        print(f"Size: ~4.65 GB")
        print(f"Destination: {tar_file}")
        download_file(dataset_url, tar_file)
    
    # Extract
    print(f"\nExtracting to: {data_dir}")
    with tarfile.open(tar_file, 'r:gz') as tar:
        tar.extractall(data_dir)
    
    print("\n✓ Dataset ready!")
    print(f"Location: {data_dir / 'food-101'}")
    
    # Show structure
    food101_dir = data_dir / "food-101"
    if food101_dir.exists():
        images_dir = food101_dir / "images"
        categories = sorted([d.name for d in images_dir.iterdir() if d.is_dir()])
        print(f"\nFound {len(categories)} food categories")
        print("Sample categories:", categories[:10])

if __name__ == "__main__":
    main()
