"""
Hybrid Model Training: Food-101 + Indonesian Foods
Fine-tune ResNet50 to recognize both international and Indonesian foods
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from torchvision import models, transforms
from PIL import Image
import json
from pathlib import Path
import logging
from typing import List, Tuple, Dict
from tqdm import tqdm
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HybridFoodDataset(Dataset):
    """
    Dataset combining Food-101 and Indonesian foods
    """
    
    def __init__(
        self, 
        food101_dir: Path,
        indonesian_dir: Path,
        class_names: List[str],
        transform=None
    ):
        """
        Args:
            food101_dir: Path to Food-101 dataset
            indonesian_dir: Path to Indonesian food images
            class_names: List of all class names (Food-101 + Indonesian)
            transform: Image transformations
        """
        self.transform = transform
        self.class_names = class_names
        self.class_to_idx = {name: idx for idx, name in enumerate(class_names)}
        
        # Collect image paths and labels
        self.samples = []
        
        # Food-101 images (if exists)
        if food101_dir and food101_dir.exists():
            self._load_food101(food101_dir)
        
        # Indonesian food images
        if indonesian_dir and indonesian_dir.exists():
            self._load_indonesian(indonesian_dir)
        
        logger.info(f"Loaded {len(self.samples)} total images")
    
    def _load_food101(self, food101_dir: Path):
        """Load Food-101 dataset images"""
        logger.info("Loading Food-101 images...")
        
        images_dir = food101_dir / "images"
        
        if not images_dir.exists():
            logger.warning(f"Food-101 images not found at {images_dir}")
            return
        
        for class_dir in images_dir.iterdir():
            if not class_dir.is_dir():
                continue
            
            class_name = class_dir.name
            
            if class_name not in self.class_to_idx:
                # Add new class
                self.class_to_idx[class_name] = len(self.class_names)
                self.class_names.append(class_name)
            
            class_idx = self.class_to_idx[class_name]
            
            # Collect images
            for img_path in class_dir.glob('*.jpg'):
                self.samples.append((img_path, class_idx))
        
        logger.info(f"  Loaded {len([s for s in self.samples if s[1] < 101])} Food-101 images")
    
    def _load_indonesian(self, indonesian_dir: Path):
        """Load Indonesian food images"""
        logger.info("Loading Indonesian food images...")
        
        count = 0
        
        for class_dir in indonesian_dir.iterdir():
            if not class_dir.is_dir():
                continue
            
            class_name = class_dir.name
            
            if class_name not in self.class_to_idx:
                # Add new Indonesian class
                self.class_to_idx[class_name] = len(self.class_names)
                self.class_names.append(class_name)
            
            class_idx = self.class_to_idx[class_name]
            
            # Collect images
            images = list(class_dir.glob('*.jpg')) + list(class_dir.glob('*.png'))
            
            for img_path in images:
                self.samples.append((img_path, class_idx))
                count += 1
        
        logger.info(f"  Loaded {count} Indonesian food images")
    
    def __len__(self):
        return len(self.samples)
    
    def __getitem__(self, idx):
        img_path, label = self.samples[idx]
        
        # Load image
        try:
            image = Image.open(img_path).convert('RGB')
        except Exception as e:
            logger.error(f"Error loading {img_path}: {e}")
            # Return a black image
            image = Image.new('RGB', (224, 224), color='black')
        
        # Apply transforms
        if self.transform:
            image = self.transform(image)
        
        return image, label


def create_hybrid_model(num_classes: int, pretrained: bool = True) -> nn.Module:
    """
    Create ResNet50 model for hybrid food classification
    
    Args:
        num_classes: Total number of classes (Food-101 + Indonesian)
        pretrained: Use pretrained ImageNet weights
    
    Returns:
        Modified ResNet50 model
    """
    # Load pretrained ResNet50
    model = models.resnet50(pretrained=pretrained)
    
    # Modify final layer for our number of classes
    num_features = model.fc.in_features
    model.fc = nn.Linear(num_features, num_classes)
    
    return model


def train_hybrid_model(
    model: nn.Module,
    train_loader: DataLoader,
    val_loader: DataLoader,
    num_epochs: int,
    device: torch.device,
    output_dir: Path
):
    """
    Train the hybrid food classification model
    
    Args:
        model: PyTorch model
        train_loader: Training data loader
        val_loader: Validation data loader
        num_epochs: Number of training epochs
        device: Device (cuda/cpu)
        output_dir: Directory to save checkpoints
    """
    
    # Loss and optimizer
    criterion = nn.CrossEntropyLoss()
    
    # Different learning rates for pretrained layers and new layer
    optimizer = optim.Adam([
        {'params': model.fc.parameters(), 'lr': 1e-3},  # New layer: higher LR
        {'params': [p for n, p in model.named_parameters() if 'fc' not in n], 'lr': 1e-4}  # Pretrained: lower LR
    ])
    
    scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=5, gamma=0.1)
    
    # Training history
    history = {
        'train_loss': [],
        'train_acc': [],
        'val_loss': [],
        'val_acc': []
    }
    
    best_val_acc = 0.0
    
    for epoch in range(num_epochs):
        logger.info(f"\nEpoch {epoch+1}/{num_epochs}")
        logger.info("-" * 60)
        
        # Training phase
        model.train()
        train_loss = 0.0
        train_correct = 0
        train_total = 0
        
        pbar = tqdm(train_loader, desc="Training")
        
        for inputs, labels in pbar:
            inputs = inputs.to(device)
            labels = labels.to(device)
            
            # Forward
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            
            # Backward
            loss.backward()
            optimizer.step()
            
            # Statistics
            train_loss += loss.item() * inputs.size(0)
            _, predicted = torch.max(outputs, 1)
            train_total += labels.size(0)
            train_correct += (predicted == labels).sum().item()
            
            # Update progress bar
            pbar.set_postfix({
                'loss': f"{loss.item():.4f}",
                'acc': f"{100 * train_correct / train_total:.2f}%"
            })
        
        epoch_train_loss = train_loss / train_total
        epoch_train_acc = 100 * train_correct / train_total
        
        # Validation phase
        model.eval()
        val_loss = 0.0
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for inputs, labels in tqdm(val_loader, desc="Validation"):
                inputs = inputs.to(device)
                labels = labels.to(device)
                
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                
                val_loss += loss.item() * inputs.size(0)
                _, predicted = torch.max(outputs, 1)
                val_total += labels.size(0)
                val_correct += (predicted == labels).sum().item()
        
        epoch_val_loss = val_loss / val_total
        epoch_val_acc = 100 * val_correct / val_total
        
        # Update history
        history['train_loss'].append(epoch_train_loss)
        history['train_acc'].append(epoch_train_acc)
        history['val_loss'].append(epoch_val_loss)
        history['val_acc'].append(epoch_val_acc)
        
        logger.info(f"Train Loss: {epoch_train_loss:.4f} | Train Acc: {epoch_train_acc:.2f}%")
        logger.info(f"Val Loss: {epoch_val_loss:.4f} | Val Acc: {epoch_val_acc:.2f}%")
        
        # Save best model
        if epoch_val_acc > best_val_acc:
            best_val_acc = epoch_val_acc
            
            checkpoint_path = output_dir / "hybrid_food_classifier_best.pth"
            
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_acc': best_val_acc,
                'history': history
            }, checkpoint_path)
            
            logger.info(f"✓ Saved best model: {best_val_acc:.2f}% val acc")
        
        # Step scheduler
        scheduler.step()
    
    # Save final model
    final_path = output_dir / "hybrid_food_classifier_final.pth"
    torch.save(model.state_dict(), final_path)
    
    # Save history
    history_path = output_dir / "training_history.json"
    with open(history_path, 'w') as f:
        json.dump(history, f, indent=2)
    
    logger.info(f"\n✓ Training complete!")
    logger.info(f"  Best validation accuracy: {best_val_acc:.2f}%")
    logger.info(f"  Models saved to: {output_dir}")
    
    return history


def main():
    """Main training pipeline"""
    
    # Paths
    script_dir = Path(__file__).parent
    backend_dir = script_dir.parent
    dataset_dir = backend_dir / "dataset"
    
    food101_dir = dataset_dir / "food-101"  # Optional: if you have Food-101
    indonesian_dir = dataset_dir / "indonesian_foods"
    output_dir = backend_dir / "models"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    logger.info("="*60)
    logger.info("Hybrid Food Classification Model Training")
    logger.info("="*60)
    
    # Check dataset
    if not indonesian_dir.exists():
        logger.error(f"Indonesian dataset not found at {indonesian_dir}")
        logger.error("Run scrape_indonesian_foods.py first!")
        return
    
    # Device
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    logger.info(f"Using device: {device}")
    
    # Data transforms
    train_transform = transforms.Compose([
        transforms.Resize((256, 256)),
        transforms.RandomCrop(224),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
    
    val_transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ])
    
    # Get class names from Indonesian dataset
    class_names = []
    for class_dir in sorted(indonesian_dir.iterdir()):
        if class_dir.is_dir():
            class_names.append(class_dir.name)
    
    logger.info(f"Found {len(class_names)} Indonesian food classes")
    
    # Create dataset
    full_dataset = HybridFoodDataset(
        food101_dir=food101_dir if food101_dir.exists() else None,
        indonesian_dir=indonesian_dir,
        class_names=class_names,
        transform=train_transform
    )
    
    # Split dataset (80% train, 20% val)
    train_size = int(0.8 * len(full_dataset))
    val_size = len(full_dataset) - train_size
    
    train_dataset, val_dataset = torch.utils.data.random_split(
        full_dataset, 
        [train_size, val_size]
    )
    
    # Update validation dataset transform
    val_dataset.dataset.transform = val_transform
    
    logger.info(f"Train samples: {len(train_dataset)}")
    logger.info(f"Val samples: {len(val_dataset)}")
    
    # Data loaders
    train_loader = DataLoader(
        train_dataset,
        batch_size=32,
        shuffle=True,
        num_workers=4,
        pin_memory=True
    )
    
    val_loader = DataLoader(
        val_dataset,
        batch_size=32,
        shuffle=False,
        num_workers=4,
        pin_memory=True
    )
    
    # Create model
    num_classes = len(class_names)
    logger.info(f"Creating model with {num_classes} classes")
    
    model = create_hybrid_model(num_classes=num_classes, pretrained=True)
    model = model.to(device)
    
    # Train
    logger.info("\nStarting training...")
    
    history = train_hybrid_model(
        model=model,
        train_loader=train_loader,
        val_loader=val_loader,
        num_epochs=10,  # Adjust as needed
        device=device,
        output_dir=output_dir
    )
    
    # Save class names
    class_names_path = output_dir / "hybrid_class_names.json"
    with open(class_names_path, 'w', encoding='utf-8') as f:
        json.dump(class_names, f, indent=2, ensure_ascii=False)
    
    logger.info(f"✓ Class names saved to: {class_names_path}")


if __name__ == "__main__":
    main()
