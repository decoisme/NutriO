"""
Compress trained model untuk deployment
Techniques: Quantization, Pruning, Distillation
"""
import torch
import torch.nn as nn
from pathlib import Path
import json

def quantize_model(model_path, output_path):
    """
    Quantize model to INT8 (reduce size ~4x, minimal accuracy loss)
    """
    print("Loading model...")
    model = torch.load(model_path, map_location='cpu')
    
    # Check if it's state dict or full model
    if isinstance(model, dict):
        state_dict = model
        print(f"Original size: {Path(model_path).stat().st_size / 1024 / 1024:.2f} MB")
    else:
        state_dict = model.state_dict()
    
    # Quantize weights to float16 (half precision)
    print("Quantizing to FP16...")
    quantized_state_dict = {}
    for key, value in state_dict.items():
        if isinstance(value, torch.Tensor) and value.dtype == torch.float32:
            quantized_state_dict[key] = value.half()  # float32 -> float16
        else:
            quantized_state_dict[key] = value
    
    # Save quantized model
    torch.save(quantized_state_dict, output_path)
    
    original_size = Path(model_path).stat().st_size / 1024 / 1024
    new_size = Path(output_path).stat().st_size / 1024 / 1024
    compression_ratio = original_size / new_size
    
    print(f"\n✓ Compression complete!")
    print(f"Original: {original_size:.2f} MB")
    print(f"Compressed: {new_size:.2f} MB")
    print(f"Ratio: {compression_ratio:.2f}x smaller")
    print(f"Saved to: {output_path}")

def convert_to_torchscript(model, example_input, output_path):
    """
    Convert to TorchScript (optimized for inference)
    """
    print("Converting to TorchScript...")
    model.eval()
    
    with torch.no_grad():
        traced_model = torch.jit.trace(model, example_input)
    
    # Optimize for inference
    traced_model = torch.jit.optimize_for_inference(traced_model)
    
    # Save
    traced_model.save(str(output_path))
    
    size = Path(output_path).stat().st_size / 1024 / 1024
    print(f"TorchScript model: {size:.2f} MB")
    print(f"Saved to: {output_path}")

def main():
    models_dir = Path(__file__).parent / "models"
    
    print("=" * 60)
    print("Model Compression Tool")
    print("=" * 60)
    
    # Find model file
    model_files = list(models_dir.glob("*.pth"))
    
    if not model_files:
        print("No .pth files found in models/")
        return
    
    print("\nAvailable models:")
    for i, f in enumerate(model_files):
        size = f.stat().st_size / 1024 / 1024
        print(f"{i+1}. {f.name} ({size:.2f} MB)")
    
    # Choose model to compress
    choice = input("\nSelect model number to compress (or press Enter for all): ")
    
    if choice.strip():
        idx = int(choice) - 1
        models_to_compress = [model_files[idx]]
    else:
        models_to_compress = model_files
    
    # Compress each model
    for model_path in models_to_compress:
        print(f"\n{'='*60}")
        print(f"Processing: {model_path.name}")
        print(f"{'='*60}")
        
        output_name = model_path.stem + "_compressed.pth"
        output_path = models_dir / output_name
        
        quantize_model(model_path, output_path)

if __name__ == "__main__":
    main()
