"""
Train SegFormer for 36 food classes
Fine-tuning from pretrained nvidia/mit-b0
"""
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from transformers import SegformerForSemanticSegmentation, SegformerImageProcessor
from PIL import Image
import json
from pathlib import Path
from tqdm import tqdm
import numpy as np

# Configuration
CONFIG = {
    "model_name": "nvidia/mit-b0",
    "num_classes": 36,
    "batch_size": 8,
    "num_epochs": 10,
    "learning_rate": 5e-5,
    "image_size": (512, 512),
    "device": "cuda" if torch.cuda.is_available() else "cpu"
}

class FoodDataset(Dataset):
    """Dataset for food classification"""
    
    def __init__(self, data_dir, processor, class_to_idx):
        self.data_dir = Path(data_dir)
        self.processor = processor
        self.class_to_idx = class_to_idx
        
        # Collect all images
        self.samples = []
        for class_dir in self.data_dir.iterdir():
            if not class_dir.is_dir():
                continue
            class_name = class_dir.name
            if class_name not in class_to_idx:
                continue
            
            class_idx = class_to_idx[class_name]
            for img_path in class_dir.glob("*.jpg"):
                self.samples.append((img_path, class_idx))
        
        print(f"Loaded {len(self.samples)} images from {data_dir}")
    
    def __len__(self):
        return len(self.samples)
    
    def __getitem__(self, idx):
        img_path, label = self.samples[idx]
        
        # Load image
        image = Image.open(img_path).convert('RGB')
        
        # Process with SegformerImageProcessor
        encoded = self.processor(images=image, return_tensors="pt")
        pixel_values = encoded['pixel_values'].squeeze(0)
        
        # For segmentation, we need a segmentation mask
        # For classification, we'll use a dummy mask and extract features
        # Create dummy segmentation mask (all pixels = class label)
        mask = torch.full((CONFIG["image_size"][0] // 4, CONFIG["image_size"][1] // 4), label, dtype=torch.long)
        
        return {
            'pixel_values': pixel_values,
            'labels': mask,
            'class_label': label
        }

def load_class_mapping():
    """Load nutrition DB and create class mapping"""
    nutrition_path = Path(__file__).parent / "models" / "nutrition_db.json"
    with open(nutrition_path, 'r', encoding='utf-8') as f:
        nutrition_db = json.load(f)
    
    classes = sorted(nutrition_db.keys())
    class_to_idx = {cls: idx for idx, cls in enumerate(classes)}
    idx_to_class = {idx: cls for cls, idx in class_to_idx.items()}
    
    return classes, class_to_idx, idx_to_class

def train_epoch(model, dataloader, optimizer, device):
    """Train for one epoch"""
    model.train()
    total_loss = 0
    correct = 0
    total = 0
    
    pbar = tqdm(dataloader, desc="Training")
    for batch in pbar:
        pixel_values = batch['pixel_values'].to(device)
        labels = batch['labels'].to(device)
        class_labels = batch['class_label'].to(device)
        
        # Forward pass
        outputs = model(pixel_values=pixel_values, labels=labels)
        loss = outputs.loss
        
        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        total_loss += loss.item()
        
        # Calculate accuracy (using segmentation output)
        logits = outputs.logits
        predictions = logits.argmax(dim=1)
        
        # Get most common class in segmentation map as prediction
        pred_classes = torch.mode(predictions.view(predictions.size(0), -1), dim=1)[0]
        correct += (pred_classes == class_labels).sum().item()
        total += class_labels.size(0)
        
        pbar.set_postfix({'loss': f'{loss.item():.4f}', 'acc': f'{100*correct/total:.2f}%'})
    
    return total_loss / len(dataloader), correct / total

def validate(model, dataloader, device):
    """Validate model"""
    model.eval()
    total_loss = 0
    correct = 0
    total = 0
    
    with torch.no_grad():
        pbar = tqdm(dataloader, desc="Validation")
        for batch in pbar:
            pixel_values = batch['pixel_values'].to(device)
            labels = batch['labels'].to(device)
            class_labels = batch['class_label'].to(device)
            
            outputs = model(pixel_values=pixel_values, labels=labels)
            loss = outputs.loss
            
            total_loss += loss.item()
            
            logits = outputs.logits
            predictions = logits.argmax(dim=1)
            pred_classes = torch.mode(predictions.view(predictions.size(0), -1), dim=1)[0]
            
            correct += (pred_classes == class_labels).sum().item()
            total += class_labels.size(0)
            
            pbar.set_postfix({'loss': f'{loss.item():.4f}', 'acc': f'{100*correct/total:.2f}%'})
    
    return total_loss / len(dataloader), correct / total

def main():
    print("=" * 60)
    print("SegFormer Training for 36 Food Classes")
    print("=" * 60)
    
    # Load class mapping
    classes, class_to_idx, idx_to_class = load_class_mapping()
    print(f"\nClasses: {len(classes)}")
    print(f"Device: {CONFIG['device']}")
    
    # Setup paths
    data_dir = Path(__file__).parent.parent / "data" / "food-36-training"
    train_dir = data_dir / "train"
    val_dir = data_dir / "val"
    
    if not train_dir.exists():
        print(f"\n✗ Training data not found: {train_dir}")
        print("Please run prepare_dataset.py first!")
        return
    
    # Initialize processor and model
    print("\nLoading pretrained model...")
    processor = SegformerImageProcessor.from_pretrained(CONFIG["model_name"])
    
    model = SegformerForSemanticSegmentation.from_pretrained(
        CONFIG["model_name"],
        num_labels=CONFIG["num_classes"],
        id2label=idx_to_class,
        label2id=class_to_idx,
        ignore_mismatched_sizes=True
    )
    model = model.to(CONFIG["device"])
    
    # Create datasets
    print("\nLoading datasets...")
    train_dataset = FoodDataset(train_dir, processor, class_to_idx)
    val_dataset = FoodDataset(val_dir, processor, class_to_idx)
    
    train_loader = DataLoader(
        train_dataset,
        batch_size=CONFIG["batch_size"],
        shuffle=True,
        num_workers=0,  # Windows compatibility
        pin_memory=True if CONFIG["device"] == "cuda" else False
    )
    
    val_loader = DataLoader(
        val_dataset,
        batch_size=CONFIG["batch_size"],
        shuffle=False,
        num_workers=0,
        pin_memory=True if CONFIG["device"] == "cuda" else False
    )
    
    # Setup optimizer
    optimizer = torch.optim.AdamW(model.parameters(), lr=CONFIG["learning_rate"])
    
    # Training loop
    print(f"\nStarting training for {CONFIG['num_epochs']} epochs...")
    best_val_acc = 0.0
    
    for epoch in range(CONFIG["num_epochs"]):
        print(f"\n{'='*60}")
        print(f"Epoch {epoch + 1}/{CONFIG['num_epochs']}")
        print(f"{'='*60}")
        
        # Train
        train_loss, train_acc = train_epoch(model, train_loader, optimizer, CONFIG["device"])
        print(f"Train Loss: {train_loss:.4f}, Train Acc: {train_acc*100:.2f}%")
        
        # Validate
        val_loss, val_acc = validate(model, val_loader, CONFIG["device"])
        print(f"Val Loss: {val_loss:.4f}, Val Acc: {val_acc*100:.2f}%")
        
        # Save best model
        if val_acc > best_val_acc:
            best_val_acc = val_acc
            save_path = Path(__file__).parent / "models" / "model_food36_best.pth"
            torch.save(model.state_dict(), save_path)
            print(f"✓ Saved best model: {save_path}")
    
    # Save final model
    final_path = Path(__file__).parent / "models" / "model_food36_final.pth"
    torch.save(model.state_dict(), final_path)
    
    # Save class mapping
    mapping_path = Path(__file__).parent / "models" / "class_mapping.json"
    with open(mapping_path, 'w') as f:
        json.dump({
            'classes': classes,
            'class_to_idx': class_to_idx,
            'idx_to_class': idx_to_class
        }, f, indent=2)
    
    print("\n" + "=" * 60)
    print("Training Complete!")
    print("=" * 60)
    print(f"Best validation accuracy: {best_val_acc*100:.2f}%")
    print(f"Best model: {save_path}")
    print(f"Final model: {final_path}")
    print(f"Class mapping: {mapping_path}")

if __name__ == "__main__":
    main()
