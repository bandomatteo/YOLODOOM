from abc import ABC, abstractmethod

class BaseDetector(ABC):
    """Abstract base class for all detectors"""
    confidence_threshold = 0
    
    def __init__(self, confidence_threshold=0.3):
        self.confidence_threshold = confidence_threshold
    
    @abstractmethod
    def detect(self, frame):
        """Detect objects in frame. Must return list of detections"""
        pass
    
    @abstractmethod
    def draw_detections(self, frame, detections):
        """Draw detections on frame"""
        pass