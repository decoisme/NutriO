"""
Multi-Food Detection Module
Detects and classifies multiple food items in a single image
"""

import torch
import torchvision.transforms as transforms
from PIL import Image
import numpy as np
from typing import List, Dict, Tuple
import logging
import cv2

logger = logging.getLogger(__name__)


class MultiFoodDetector:
    """
    Detects multiple food items in a single image using:
    1. Selective Search for region proposals
    2. Classification of each proposed region
    3. Non-Maximum Suppression (NMS) to remove duplicates
    """
    
    def __init__(self, model, class_names, transform, device, confidence_threshold=0.6):
        """
        Args:
            model: PyTorch classification model
            class_names: List of class names
            transform: Image preprocessing transform
            device: torch device (cpu/cuda)
            confidence_threshold: Minimum confidence for detection
        """
        self.model = model
        self.class_names = class_names
        self.transform = transform
        self.device = device
        self.confidence_threshold = confidence_threshold
    
    def detect_multiple_foods(self, image: Image.Image, max_detections: int = 5) -> List[Dict]:
        """
        Detect multiple food items in image
        
        Args:
            image: PIL Image
            max_detections: Maximum number of detections to return
        
        Returns:
            List of detections with bounding boxes and classifications
        """
        try:
            # Convert to OpenCV format
            image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
            
            # Generate region proposals using Selective Search
            proposals = self._generate_proposals(image_cv)
            
            # Classify each region
            detections = []
            for x, y, w, h in proposals[:100]:  # Limit to top 100 proposals
                # Extract region
                region = image.crop((x, y, x + w, y + h))
                
                # Classify
                prediction = self._classify_region(region)
                
                if prediction['confidence'] >= self.confidence_threshold:
                    detections.append({
                        'bbox': [int(x), int(y), int(w), int(h)],
                        'food_name': prediction['name'],
                        'confidence': float(prediction['confidence']),
                        'center': [int(x + w/2), int(y + h/2)]
                    })
            
            # Apply Non-Maximum Suppression
            detections = self._non_max_suppression(detections, iou_threshold=0.3)
            
            # Sort by confidence and limit
            detections = sorted(detections, key=lambda x: x['confidence'], reverse=True)[:max_detections]
            
            return detections
        
        except Exception as e:
            logger.error(f"Multi-detection error: {e}")
            # Fallback: treat entire image as single detection
            return self._fallback_single_detection(image)
    
    def _generate_proposals(self, image_cv: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        Generate region proposals using Selective Search
        
        Args:
            image_cv: OpenCV image (BGR)
        
        Returns:
            List of bounding boxes (x, y, w, h)
        """
        try:
            # Try Selective Search if OpenCV contrib is available
            ss = cv2.ximgproc.segmentation.createSelectiveSearchSegmentation()
            ss.setBaseImage(image_cv)
            ss.switchToSelectiveSearchFast()
            rects = ss.process()
            return rects.tolist()
        except AttributeError:
            # Fallback: Grid-based proposals
            logger.warning("Selective Search not available, using grid-based proposals")
            return self._grid_proposals(image_cv)
    
    def _grid_proposals(self, image_cv: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        Fallback: Generate proposals using sliding windows
        
        Args:
            image_cv: OpenCV image
        
        Returns:
            List of bounding boxes (x, y, w, h)
        """
        h, w = image_cv.shape[:2]
        proposals = []
        
        # Different scales
        scales = [0.3, 0.5, 0.7, 1.0]
        
        for scale in scales:
            window_h = int(h * scale)
            window_w = int(w * scale)
            
            # Stride = 50% of window size
            stride_h = window_h // 2
            stride_w = window_w // 2
            
            for y in range(0, h - window_h + 1, stride_h):
                for x in range(0, w - window_w + 1, stride_w):
                    proposals.append((x, y, window_w, window_h))
        
        # Add full image
        proposals.append((0, 0, w, h))
        
        return proposals
    
    def _classify_region(self, region: Image.Image) -> Dict:
        """
        Classify a single region
        
        Args:
            region: PIL Image of region
        
        Returns:
            Dictionary with name and confidence
        """
        try:
            # Preprocess
            tensor = self.transform(region).unsqueeze(0).to(self.device)
            
            # Predict
            with torch.no_grad():
                outputs = self.model(tensor)
                probabilities = torch.nn.functional.softmax(outputs, dim=1)
                confidence, predicted = torch.max(probabilities, 1)
            
            # Get result
            class_idx = predicted.item()
            class_name = self.class_names[class_idx]
            confidence_score = confidence.item()
            
            # Clean name
            food_name = class_name.replace('_', ' ').title()
            
            return {
                'name': food_name,
                'confidence': confidence_score
            }
        
        except Exception as e:
            logger.error(f"Region classification error: {e}")
            return {'name': 'Unknown', 'confidence': 0.0}
    
    def _non_max_suppression(
        self,
        detections: List[Dict],
        iou_threshold: float = 0.3
    ) -> List[Dict]:
        """
        Remove overlapping detections using Non-Maximum Suppression
        
        Args:
            detections: List of detection dictionaries
            iou_threshold: IoU threshold for suppression
        
        Returns:
            Filtered list of detections
        """
        if len(detections) == 0:
            return []
        
        # Sort by confidence (descending)
        detections = sorted(detections, key=lambda x: x['confidence'], reverse=True)
        
        keep = []
        
        while detections:
            # Keep highest confidence detection
            best = detections.pop(0)
            keep.append(best)
            
            # Remove overlapping detections
            detections = [
                det for det in detections
                if self._calculate_iou(best['bbox'], det['bbox']) < iou_threshold
                or det['food_name'] != best['food_name']  # Keep if different food
            ]
        
        return keep
    
    def _calculate_iou(self, box1: List[int], box2: List[int]) -> float:
        """
        Calculate Intersection over Union (IoU) between two boxes
        
        Args:
            box1: [x, y, w, h]
            box2: [x, y, w, h]
        
        Returns:
            IoU score (0 to 1)
        """
        x1, y1, w1, h1 = box1
        x2, y2, w2, h2 = box2
        
        # Calculate intersection
        x_left = max(x1, x2)
        y_top = max(y1, y2)
        x_right = min(x1 + w1, x2 + w2)
        y_bottom = min(y1 + h1, y2 + h2)
        
        if x_right < x_left or y_bottom < y_top:
            return 0.0
        
        intersection = (x_right - x_left) * (y_bottom - y_top)
        
        # Calculate union
        area1 = w1 * h1
        area2 = w2 * h2
        union = area1 + area2 - intersection
        
        return intersection / (union + 1e-8)
    
    def _fallback_single_detection(self, image: Image.Image) -> List[Dict]:
        """
        Fallback: Classify entire image as single detection
        
        Args:
            image: PIL Image
        
        Returns:
            List with single detection
        """
        try:
            prediction = self._classify_region(image)
            
            return [{
                'bbox': [0, 0, image.width, image.height],
                'food_name': prediction['name'],
                'confidence': prediction['confidence'],
                'center': [image.width // 2, image.height // 2]
            }]
        except:
            return []
    
    def visualize_detections(
        self,
        image: Image.Image,
        detections: List[Dict]
    ) -> Image.Image:
        """
        Draw bounding boxes and labels on image
        
        Args:
            image: Original PIL Image
            detections: List of detections
        
        Returns:
            Annotated PIL Image
        """
        import cv2
        
        # Convert to OpenCV
        image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Draw each detection
        for det in detections:
            x, y, w, h = det['bbox']
            label = f"{det['food_name']}: {det['confidence']:.2f}"
            
            # Draw box
            color = (0, 255, 0)  # Green
            cv2.rectangle(image_cv, (x, y), (x + w, y + h), color, 2)
            
            # Draw label background
            (text_w, text_h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
            cv2.rectangle(image_cv, (x, y - text_h - 10), (x + text_w, y), color, -1)
            
            # Draw label text
            cv2.putText(
                image_cv,
                label,
                (x, y - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 0, 0),  # Black text
                1
            )
        
        # Convert back to PIL
        image_rgb = cv2.cvtColor(image_cv, cv2.COLOR_BGR2RGB)
        return Image.fromarray(image_rgb)
