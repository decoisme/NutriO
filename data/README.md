# Data Directory

## Purpose

This directory is for storing the Food-101 dataset used for training the food recognition model.

**⚠️ IMPORTANT:** Dataset files are **NOT** included in Git repository due to size (5GB+).

---

## Download Dataset

See [DOWNLOAD-INSTRUCTIONS.md](DOWNLOAD-INSTRUCTIONS.md) for complete instructions.

**Quick start:**
```bash
# Download Food-101 (4.65 GB)
wget http://data.vision.ee.ethz.ch/cvl/food-101.tar.gz

# Extract here
tar -xzf food-101.tar.gz -C .
```

---

## Directory Structure

```
data/
├── DOWNLOAD-INSTRUCTIONS.md   # ← Read this first!
├── README.md                   # This file
│
├── food-101/                   # ← Dataset (NOT in Git)
│   ├── images/
│   │   ├── apple_pie/
│   │   ├── pizza/
│   │   └── ... (101 categories)
│   └── meta/
│       ├── train.txt
│       └── test.txt
│
└── food-101-subset/            # ← Optional: smaller subset
    └── ... (20-30 categories)
```

---

## Why Not in Git?

1. **Size:** 5GB+ is too large for GitHub
2. **Efficiency:** Everyone would download on every clone
3. **Terms:** GitHub isn't for data storage

**Solution:** Download separately, .gitignored

---

## For Team Members

1. **Clone repo** (dataset not included)
2. **Follow** [DOWNLOAD-INSTRUCTIONS.md](DOWNLOAD-INSTRUCTIONS.md)
3. **Verify** extraction successful
4. **Start training!**

---

## Dataset Information

**Name:** Food-101  
**Source:** ETH Zurich  
**License:** Research and academic use  
**Size:** 4.65 GB compressed  
**Images:** 101,000 total  
**Categories:** 101 food types  
**Link:** https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/
