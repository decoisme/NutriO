"""
Quantize trained model to reduce size and memory usage
Converts FP32 (32-bit float) to INT8 (8-bit integer)
Reduces model size by ~75% with minimal accuracy loss
"""
import torch
import json
import os
from torchvision import models

def quantize_model(input_path: str, output_path: str, class_names_path: str):
    """
    Quantize model from FP32 to INT8
    
    Args:
        input_path: Path to original .pth file
        output_path: Path to save quantized model
        class_names_path: Path to class_names.json
    """
    print(f"📦 Loading original model from {input_path}...")
    
    # Load class names to get num_classes
    with open(class_names_path, 'r') as f:
        class_names = json.load(f)
    num_classes = len(class_names)
    
    # Load original model
    model = models.resnet50(weights=None)
    model.fc = torch.nn.Linear(model.fc.in_features, num_classes)
    
    # Load trained weights
    device = torch.device("cpu")
    model.load_state_dict(torch.load(input_path, map_location=device))
    model.eval()
    
    print(f"✅ Original model loaded ({num_classes} classes)")
    
    # Quantize
    print("🔧 Quantizing model to INT8...")
    quantized_model = torch.quantization.quantize_dynamic(
        model,
        {torch.nn.Linear, torch.nn.Conv2d},  # Layers to quantize
        dtype=torch.qint8  # INT8 quantization
    )
    
    print("💾 Saving quantized model...")
    torch.save(quantized_model.state_dict(), output_path)
    
    # Check sizes
    original_size = os.path.getsize(input_path) / (1024 * 1024)  # MB
    quantized_size = os.path.getsize(output_path) / (1024 * 1024)  # MB
    reduction = ((original_size - quantized_size) / original_size) * 100
    
    print(f"\n✅ Quantization complete!")
    print(f"   Original:  {original_size:.1f} MB")
    print(f"   Quantized: {quantized_size:.1f} MB")
    print(f"   Reduced:   {reduction:.1f}%")
    print(f"\n📁 Saved to: {output_path}")

if __name__ == "__main__":
    import sys
    
    # Paths
    models_dir = os.path.join(os.path.dirname(__file__), "models")
    input_model = os.path.join(models_dir, "food_classifier.pth")
    output_model = os.path.join(models_dir, "food_classifier_quantized.pth")
    class_names_file = os.path.join(models_dir, "class_names.json")
    
    if not os.path.exists(input_model):
        print(f"❌ Error: Original model not found at {input_model}")
        print("   Please download it first with download_model.py")
        sys.exit(1)
    
    quantize_model(input_model, output_model, class_names_file)
    
    print("\n💡 To use quantized model, update main.py:")
    print("   model_path = 'models/food_classifier_quantized.pth'")
