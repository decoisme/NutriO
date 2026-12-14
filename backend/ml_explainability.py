"""
ML Explainability Module
Implements Grad-CAM for visual explanation of model predictions
"""

import torch
import torch.nn.functional as F
import numpy as np
from PIL import Image
import io
import base64
from typing import Dict, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class GradCAM:
    """
    Gradient-weighted Class Activation Mapping (Grad-CAM)
    Visualizes which regions of the image the model focuses on
    """
    
    def __init__(self, model, target_layer):
        """
        Args:
            model: PyTorch model
            target_layer: Layer to visualize (e.g., model.layer4 for ResNet)
        """
        self.model = model
        self.target_layer = target_layer
        self.gradients = None
        self.activations = None
        
        # Register hooks
        target_layer.register_forward_hook(self._save_activation)
        target_layer.register_backward_hook(self._save_gradient)
    
    def _save_activation(self, module, input, output):
        """Hook to save forward pass activations"""
        self.activations = output.detach()
    
    def _save_gradient(self, module, grad_input, grad_output):
        """Hook to save backward pass gradients"""
        self.gradients = grad_output[0].detach()
    
    def generate_cam(self, image_tensor: torch.Tensor, target_class: Optional[int] = None) -> np.ndarray:
        """
        Generate Class Activation Map
        
        Args:
            image_tensor: Input image tensor [1, 3, H, W]
            target_class: Target class index (None = highest prediction)
        
        Returns:
            cam: Heatmap as numpy array [H, W]
        """
        # Forward pass
        self.model.eval()
        output = self.model(image_tensor)
        
        # Get target class
        if target_class is None:
            target_class = output.argmax(dim=1).item()
        
        # Backward pass for target class
        self.model.zero_grad()
        class_score = output[0, target_class]
        class_score.backward()
        
        # Get gradients and activations
        gradients = self.gradients[0]  # [C, H', W']
        activations = self.activations[0]  # [C, H', W']
        
        # Global average pooling on gradients
        weights = gradients.mean(dim=(1, 2), keepdim=True)  # [C, 1, 1]
        
        # Weighted combination of activation maps
        cam = (weights * activations).sum(dim=0)  # [H', W']
        
        # Apply ReLU (only positive contributions)
        cam = F.relu(cam)
        
        # Normalize to [0, 1]
        cam = cam.cpu().numpy()
        cam = (cam - cam.min()) / (cam.max() - cam.min() + 1e-8)
        
        return cam
    
    def overlay_heatmap(
        self, 
        image: Image.Image, 
        cam: np.ndarray,
        alpha: float = 0.4,
        colormap: str = 'jet'
    ) -> Image.Image:
        """
        Overlay heatmap on original image
        
        Args:
            image: Original PIL Image
            cam: Class activation map [H, W]
            alpha: Transparency of heatmap
            colormap: Colormap name ('jet', 'viridis', 'hot')
        
        Returns:
            Overlayed PIL Image
        """
        import cv2
        
        # Resize CAM to match image size
        cam_resized = cv2.resize(cam, (image.width, image.height))
        
        # Apply colormap
        if colormap == 'jet':
            heatmap = cv2.applyColorMap(np.uint8(255 * cam_resized), cv2.COLORMAP_JET)
        elif colormap == 'hot':
            heatmap = cv2.applyColorMap(np.uint8(255 * cam_resized), cv2.COLORMAP_HOT)
        else:
            heatmap = cv2.applyColorMap(np.uint8(255 * cam_resized), cv2.COLORMAP_VIRIDIS)
        
        # Convert BGR to RGB
        heatmap = cv2.cvtColor(heatmap, cv2.COLOR_BGR2RGB)
        
        # Convert image to numpy
        image_np = np.array(image)
        
        # Blend
        overlayed = cv2.addWeighted(image_np, 1 - alpha, heatmap, alpha, 0)
        
        return Image.fromarray(overlayed)
    
    def generate_explanation(
        self,
        image: Image.Image,
        image_tensor: torch.Tensor,
        predicted_class: int,
        confidence: float
    ) -> Dict:
        """
        Generate complete explanation with visualization
        
        Args:
            image: Original PIL Image
            image_tensor: Preprocessed tensor
            predicted_class: Predicted class index
            confidence: Prediction confidence
        
        Returns:
            Dictionary with explanation data and base64-encoded heatmap
        """
        try:
            # Generate CAM
            cam = self.generate_cam(image_tensor, predicted_class)
            
            # Create overlay
            overlay = self.overlay_heatmap(image, cam, alpha=0.4)
            
            # Convert to base64
            buffer = io.BytesIO()
            overlay.save(buffer, format='PNG')
            heatmap_base64 = base64.b64encode(buffer.getvalue()).decode()
            
            # Analyze focus regions
            focus_intensity = cam.max()
            focus_spread = (cam > 0.5).sum() / cam.size  # Percentage of high-attention area
            
            return {
                "heatmap_image": f"data:image/png;base64,{heatmap_base64}",
                "focus_intensity": float(focus_intensity),
                "focus_spread": float(focus_spread),
                "explanation": self._generate_text_explanation(focus_intensity, focus_spread, confidence)
            }
        
        except Exception as e:
            logger.error(f"Error generating explanation: {e}")
            return {
                "heatmap_image": None,
                "explanation": "Could not generate visual explanation"
            }
    
    def _generate_text_explanation(
        self,
        focus_intensity: float,
        focus_spread: float,
        confidence: float
    ) -> str:
        """Generate human-readable explanation"""
        
        if confidence > 0.9:
            conf_text = "sangat yakin"
        elif confidence > 0.7:
            conf_text = "cukup yakin"
        else:
            conf_text = "kurang yakin"
        
        if focus_intensity > 0.8 and focus_spread < 0.3:
            focus_text = "fokus pada area spesifik yang jelas"
        elif focus_intensity > 0.6:
            focus_text = "fokus pada beberapa area kunci"
        else:
            focus_text = "perhatian tersebar di beberapa area"
        
        return f"Model {conf_text} dengan prediksi ini. Analisis visual menunjukkan {focus_text}. Area yang disorot merah menunjukkan bagian gambar yang paling mempengaruhi keputusan model."


def image_to_base64(image: Image.Image) -> str:
    """Convert PIL Image to base64 string"""
    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    return base64.b64encode(buffer.getvalue()).decode()
