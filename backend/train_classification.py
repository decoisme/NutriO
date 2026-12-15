"""
Train EfficientNet-B0 for food classification (36 classes)
Much faster than SegFormer for classification tasks
"""
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms, models
from PIL import Image
import json
from pathlib import Path
from tqdm import tqdm
import timm  # pip install timm

# Configuration
CONFIG = {
    "model_name": "efficientnet_b0",
    "num_classes": 36,
    "batch_size": 32,  # Larger batch for faster training
    "num_epochs": 15,
    "learning_rate": 1e-4,
    "image_size": 224,
    "device": "cuda" if torch.cuda.is_available() else "cpu"
}

class FoodDataset(Dataset):
    """Simple classification dataset"""
    
    def __init__(self, data_dir, transform, class_to_idx):
        self.data_dir = Path(data_dir)
        self.transform = transform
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
        image = Image.open(img_path).convert('RGB')
        
        if self.transform:
            image = self.transform(image)
        
        return image, label

def load_class_mapping():
    """Load nutrition DB and create class mapping"""
    nutrition_path = Path(__file__).parent / "models" / "nutrition_db.json"
    with open(nutrition_path, 'r', encoding='utf-8') as f:
        nutrition_db = json.load(f)
    
    classes = sorted(nutrition_db.keys())
    class_to_idx = {cls: idx for idx, cls in enumerate(classes)}
    idx_to_class = {idx: cls for cls, idx in class_to_idx.items()}
    
    return classes, class_to_idx, idx_to_class

def train_epoch(model, dataloader, criterion, optimizer, device):
    """Train for one epoch"""
    model.train()
    total_loss = 0
    correct = 0
    total = 0
    
    pbar = tqdm(dataloader, desc="Training")
    for images, labels in pbar:
        images, labels = images.to(device), labels.to(device)
        
        # Forward
        outputs = model(images)
        loss = criterion(outputs, labels)
        
        # Backward
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        # Metrics
        total_loss += loss.item()
        _, predicted = outputs.max(1)
        total += labels.size(0)
        correct += predicted.eq(labels).sum().item()
        
        pbar.set_postfix({
            'loss': f'{loss.item():.4f}',
            'acc': f'{100.*correct/total:.2f}%'
        })
    
    return total_loss / len(dataloader), 100. * correct / total

def validate(model, dataloader, criterion, device):
    """Validate model"""
    model.eval()
    total_loss = 0
    correct = 0
    total = 0
    
    with torch.no_grad():
        pbar = tqdm(dataloader, desc="Validation")
        for images, labels in pbar:
            images, labels = images.to(device), labels.to(device)
            
            outputs = model(images)
            loss = criterion(outputs, labels)
            
            total_loss += loss.item()
            _, predicted = outputs.max(1)
            total += labels.size(0)
            correct += predicted.eq(labels).sum().item()
            
            pbar.set_postfix({
                'loss': f'{loss.item():.4f}',
                'acc': f'{100.*correct/total:.2f}%'
            })
    
    return total_loss / len(dataloader), 100. * correct / total

def main():
    print("=" * 70)
    print("EfficientNet Training for 36 Food Classes")
    print("=" * 70)
    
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
    
    # Data transforms
    train_transform = transforms.Compose([
        transforms.Resize((CONFIG['image_size'], CONFIG['image_size'])),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(brightness=0.2, contrast=0.2),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
    
    val_transform = transforms.Compose([
        transforms.Resize((CONFIG['image_size'], CONFIG['image_size'])),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
    
    # Create datasets
    print("\nLoading datasets...")
    train_dataset = FoodDataset(train_dir, train_transform, class_to_idx)
    val_dataset = FoodDataset(val_dir, val_transform, class_to_idx)
    
    train_loader = DataLoader(
        train_dataset,
        batch_size=CONFIG['batch_size'],
        shuffle=True,
        num_workers=0,
        pin_memory=True if CONFIG['device'] == 'cuda' else False
    )
    
    val_loader = DataLoader(
        val_dataset,
        batch_size=CONFIG['batch_size'],
        shuffle=False,
        num_workers=0,
        pin_memory=True if CONFIG['device'] == 'cuda' else False
    )
    
    # Create model
    print("\nCreating model...")
    try:
        # Try using timm (better pretrained models)
        model = timm.create_model(
            CONFIG['model_name'],
            pretrained=True,
            num_classes=CONFIG['num_classes']
        )
    except:
        # Fallback to torchvision
        print("Using torchvision EfficientNet")
        model = models.efficientnet_b0(pretrained=True)
        model.classifier[1] = nn.Linear(model.classifier[1].in_features, CONFIG['num_classes'])
    
    model = model.to(CONFIG['device'])
    
    # Loss and optimizer
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.AdamW(model.parameters(), lr=CONFIG['learning_rate'])
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, CONFIG['num_epochs'])
    
    # Training loop
    print(f"\nStarting training for {CONFIG['num_epochs']} epochs...")
    print(f"Total batches per epoch: {len(train_loader)}")
    
    best_val_acc = 0.0
    
    for epoch in range(CONFIG['num_epochs']):
        print(f"\n{'='*70}")
        print(f"Epoch {epoch + 1}/{CONFIG['num_epochs']}")
        print(f"{'='*70}")
        
        # Train
        train_loss, train_acc = train_epoch(model, train_loader, criterion, optimizer, CONFIG['device'])
        print(f"Train Loss: {train_loss:.4f}, Train Acc: {train_acc:.2f}%")
        
        # Validate
        val_loss, val_acc = validate(model, val_loader, criterion, CONFIG['device'])
        print(f"Val Loss: {val_loss:.4f}, Val Acc: {val_acc:.2f}%")
        
        # Update learning rate
        scheduler.step()
        
        # Save best model
        if val_acc > best_val_acc:
            best_val_acc = val_acc
            save_path = Path(__file__).parent / "models" / "model_food36_classification_best.pth"
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_acc': val_acc,
                'config': CONFIG
            }, save_path)
            print(f"✓ Saved best model (acc: {val_acc:.2f}%)")
    
    # Save final model
    final_path = Path(__file__).parent / "models" / "model_food36_classification_final.pth"
    torch.save(model.state_dict(), final_path)
    
    # Save class mapping
    mapping_path = Path(__file__).parent / "models" / "class_mapping.json"
    with open(mapping_path, 'w') as f:
        json.dump({
            'classes': classes,
            'class_to_idx': class_to_idx,
            'idx_to_class': idx_to_class,
            'model_type': 'classification',
            'model_name': CONFIG['model_name']
        }, f, indent=2)
    
    print("\n" + "=" * 70)
    print("Training Complete!")
    print("=" * 70)
    print(f"Best validation accuracy: {best_val_acc:.2f}%")
    print(f"Best model: {save_path}")
    print(f"Final model: {final_path}")
    print(f"Class mapping: {mapping_path}")

if __name__ == "__main__":
    main()
