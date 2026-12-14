# Dataset Download Instructions

**⚠️ IMPORTANT:** Dataset files are NOT included in Git repository due to size (5GB+).

---

## Food-101 Dataset

### Option 1: Direct Download (Recommended)

```bash
# Download dataset (4.65 GB)
wget http://data.vision.ee.ethz.ch/cvl/food-101.tar.gz

# Extract to data folder
tar -xzf food-101.tar.gz -C data/

# Verify extraction
ls data/food-101/
# Should see: images/ meta/ README.txt
```

### Option 2: Manual Download

1. Go to: https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/
2. Download `food-101.tar.gz` (4.65 GB)
3. Extract to `data/food-101/`

### Option 3: Google Drive (Backup)

**Link:** [To be added after upload]  
**Size:** 4.65 GB  
**Password:** None

---

## Dataset Structure

After extraction, you should have:

```
data/
└── food-101/
    ├── images/
    │   ├── apple_pie/
    │   ├── baby_back_ribs/
    │   ├── baklava/
    │   └── ... (101 categories)
    ├── meta/
    │   ├── train.txt
    │   ├── test.txt
    │   └── classes.txt
    └── README.txt
```

**Total:**
- 101 food categories
- 101,000 images
- 1,000 images per category
- Split: 75,750 train / 25,250 test

---

## Verify Download

```python
import os

# Check if dataset exists
dataset_path = 'data/food-101'
if os.path.exists(dataset_path):
    print("✅ Dataset found!")
    
    # Count images
    images_path = os.path.join(dataset_path, 'images')
    num_categories = len(os.listdir(images_path))
    print(f"📊 Categories: {num_categories}")
else:
    print("❌ Dataset not found. Please download first.")
```

---

## For Team Members

1. **Clone repository** (dataset NOT included)
   ```bash
   git clone <repo-url>
   cd NutriO
   ```

2. **Download dataset** (choose option above)
   ```bash
   wget http://data.vision.ee.ethz.ch/cvl/food-101.tar.gz
   tar -xzf food-101.tar.gz -C data/
   ```

3. **Verify**
   ```bash
   ls data/food-101/
   # Should see: images/ meta/ README.txt
   ```

4. **Ready to train!**
   ```bash
   cd ml/training
   python train.py
   ```

---

## Subset for Quick Testing

Jika mau training cepat (testing), bisa pakai subset:

```python
# Create subset (20 categories, 100 images each)
python ml/preprocessing/create_subset.py --categories 20 --images 100
```

Ini akan create `data/food-101-subset/` yang lebih kecil (~200MB).

---

## License

Food-101 dataset:
- **Source:** ETH Zurich
- **License:** Research and academic use allowed
- **Citation:** 
  ```
  @inproceedings{bossard14,
    title = {Food-101 -- Mining Discriminative Components with Random Forests},
    author = {Bossard, Lukas and Guillaumin, Matthieu and Van Gool, Luc},
    booktitle = {European Conference on Computer Vision},
    year = {2014}
  }
  ```

---

**Last Updated:** 2026-12-14  
**Status:** Instructions ready, waiting for dataset upload
