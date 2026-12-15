"""
Prepare Food-101 subset for 36 classes matching nutrition_db.json
"""
import json
import shutil
from pathlib import Path
from collections import defaultdict

# Food-101 to nutrition_db mapping
# Map Food-101 class names to our nutrition_db keys
FOOD_MAPPING = {
    # Exact matches or close equivalents in Food-101
    "apple_pie": "apple",           # Use apple for apple pie
    "banana": "banana",
    "strawberry_shortcake": "strawberry",
    "chicken_wings": "fried_chicken",
    "fried_rice": "fried_rice",
    "french_fries": "french_fries",
    "pizza": "pizza",
    "hamburger": "burger",
    "hot_dog": "hot_dog",
    "ice_cream": "ice_cream",
    "omelette": "egg",              # Egg dish
    "pancakes": "pancake",
    "spaghetti_carbonara": "pasta",
    "sushi": "sushi",
    "steak": "beef",
    "pork_chop": "pork",
    "grilled_salmon": "salmon",
    "fish_and_chips": "fish",
    "chicken_curry": "chicken_curry",
    "bread_pudding": "bread",
    "caesar_salad": "salad",
    "caprese_salad": "salad",
    "greek_salad": "salad",
    "edamame": "edamame",
    "miso_soup": "soup",
    "ramen": "noodles",
    "tacos": "taco",
    "nachos": "nachos",
    "churros": "churros",
    "dumplings": "dumpling",
    "spring_rolls": "spring_roll",
    "samosa": "samosa",
    "carrot_cake": "carrot",
    "chocolate_cake": "cake",
    "cheesecake": "cheese",
    "waffles": "waffle",
}

def load_nutrition_db():
    """Load nutrition database to get our 36 target classes"""
    nutrition_path = Path(__file__).parent / "models" / "nutrition_db.json"
    with open(nutrition_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def prepare_subset():
    """Prepare dataset subset with our 36 classes"""
    
    print("=" * 60)
    print("Preparing Food-101 Subset for Training")
    print("=" * 60)
    
    # Load nutrition DB
    nutrition_db = load_nutrition_db()
    target_classes = list(nutrition_db.keys())
    print(f"\nTarget classes ({len(target_classes)}):")
    for cls in target_classes:
        print(f"  - {cls}: {nutrition_db[cls]['display_name']}")
    
    # Setup paths
    data_dir = Path(__file__).parent.parent / "data"
    food101_dir = data_dir / "food-101" / "images"
    output_dir = data_dir / "food-36-training"
    
    if not food101_dir.exists():
        print(f"\n✗ Food-101 not found at: {food101_dir}")
        print("Please run download_dataset.py first!")
        return
    
    # Create output directory
    output_dir.mkdir(exist_ok=True)
    train_dir = output_dir / "train"
    val_dir = output_dir / "val"
    train_dir.mkdir(exist_ok=True)
    val_dir.mkdir(exist_ok=True)
    
    # Get available Food-101 classes
    available_classes = [d.name for d in food101_dir.iterdir() if d.is_dir()]
    print(f"\nFood-101 has {len(available_classes)} classes")
    
    # Map and copy images
    class_counts = defaultdict(int)
    
    print("\nMapping Food-101 to our 36 classes...")
    print("-" * 60)
    
    for food101_class, nutrition_class in FOOD_MAPPING.items():
        if nutrition_class not in target_classes:
            continue
            
        source_dir = food101_dir / food101_class
        if not source_dir.exists():
            print(f"⚠ Skipping {food101_class} (not found)")
            continue
        
        # Create target directories
        train_target = train_dir / nutrition_class
        val_target = val_dir / nutrition_class
        train_target.mkdir(exist_ok=True)
        val_target.mkdir(exist_ok=True)
        
        # Copy images (80% train, 20% val)
        images = list(source_dir.glob("*.jpg"))
        split_idx = int(len(images) * 0.8)
        
        train_images = images[:split_idx]
        val_images = images[split_idx:]
        
        # Copy with renaming to avoid conflicts
        for img in train_images:
            target = train_target / f"{food101_class}_{img.name}"
            if not target.exists():
                shutil.copy2(img, target)
        
        for img in val_images:
            target = val_target / f"{food101_class}_{img.name}"
            if not target.exists():
                shutil.copy2(img, target)
        
        class_counts[nutrition_class] += len(images)
        print(f"✓ {nutrition_class:20} ← {food101_class:30} ({len(images)} images)")
    
    # Summary
    print("\n" + "=" * 60)
    print("Dataset Preparation Complete!")
    print("=" * 60)
    print(f"\nOutput: {output_dir}")
    print(f"\nClass distribution:")
    for cls in sorted(class_counts.keys()):
        count = class_counts[cls]
        train_count = len(list((train_dir / cls).glob("*.jpg")))
        val_count = len(list((val_dir / cls).glob("*.jpg")))
        print(f"  {cls:20} - {count:4} total ({train_count:4} train, {val_count:3} val)")
    
    total_train = sum(len(list((train_dir / cls).glob("*.jpg"))) for cls in class_counts.keys())
    total_val = sum(len(list((val_dir / cls).glob("*.jpg"))) for cls in class_counts.keys())
    
    print(f"\nTotal: {total_train} train, {total_val} val images")
    print(f"Classes with data: {len(class_counts)}/{len(target_classes)}")
    
    # Check missing classes
    missing = set(target_classes) - set(class_counts.keys())
    if missing:
        print(f"\n⚠ Missing classes (no Food-101 mapping):")
        for cls in sorted(missing):
            print(f"  - {cls}: {nutrition_db[cls]['display_name']}")
        print("\nNote: You may need to find additional images for these classes")

if __name__ == "__main__":
    prepare_subset()
