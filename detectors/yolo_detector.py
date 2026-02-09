import cv2 as cv
import numpy as np
from ultralytics import YOLO
from .base_detector import BaseDetector

class YOLODetector(BaseDetector):
    def __init__(self, model_path="model/best.pt", confidence_threshold=0.3, classes=None):
        super().__init__(confidence_threshold=confidence_threshold)
        self.model = YOLO(model_path)
        self.classes = classes

    def detect(self, frame):
        """Detect enemies in frame using YOLO"""
        results = self.model(frame, conf=self.confidence_threshold, classes=self.classes, verbose=False)

        detections = []

        for result in results:
            # Bounding boxes
            boxes_enemy = result.boxes  

            # Bounding boxes coordinates
            xyxys_enemy = boxes_enemy.xyxy 

            # Center of the boxes
            centers_enemy = boxes_enemy.xywh  

            for xyxy_enemy, center_enemy in zip(xyxys_enemy, centers_enemy):
                
                width = int(center_enemy[2])
                height = int(center_enemy[3])

                aspect_ratio = width / height if height > 0 else 0
                
                # Filter out detections with weird aspect ratios 
                if aspect_ratio > 1.2:
                    continue
                
                detections.append(
                    {
                        "xyxy": xyxy_enemy,
                        "center": (int(center_enemy[0]), int(center_enemy[1])),
                        "width": int(center_enemy[2]),  # something.xywh returns [x_center, y_center, width_of_bb, height_of_bb]
                        "height": int(center_enemy[3]),
                    }
                )

        return detections

    def draw_detections(self, frame, detections, color=(0, 255, 0), thickness=2):
        """Draw bounding boxes for all detections on the frame"""
        for det in detections:
            xyxy = det["xyxy"]
            cv.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])), color, thickness)
        return frame

    def _find_closest_to_center(self, detections, screen_center):
        if not detections:
            return None

        screen_x, screen_y = screen_center
        closest = None
        min_distance = float("inf")

        for det in detections:
            center_x, center_y = det["center"]
            dx = center_x - screen_x
            dy = center_y - screen_y
            distance = np.sqrt(dx**2 + dy**2)

            if distance < min_distance:
                min_distance = distance
                closest = det.copy()
                closest.update({"dx": dx, "dy": dy, "distance": distance})

        return closest

    def draw_closest_enemy(self, frame, detections, color=(0, 0, 255)):
        """Highlight selected target with box, dot, and arrow"""

        if not detections:
            return frame, None

        screen_center = (frame.shape[1] // 2, frame.shape[0] // 2)
        closest = self._find_closest_to_center(detections, screen_center)
        if closest is None:
            return frame, None
        xyxy = closest["xyxy"]
        center = closest["center"]

        # Red box
        cv.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])), color, 3)

        # Blue dot
        cv.circle(frame, center, 5, (255, 0, 0), -1)

        # Yellow arrow
        cv.arrowedLine(frame, screen_center, center, (255, 255, 0), 2)

        return frame, closest
    
    def get_class_names(self):
        """Get dictionary of class IDs and names from the model"""
        return self.model.names
