import cv2 as cv

class Visualizer:
    """Handles all drawing operations"""

    @staticmethod
    def draw_crosshair(frame, center, color=(0, 0, 255), radius=5):
        cv.circle(frame, center, radius, color, -1)

    @staticmethod
    def draw_debug_info(frame, target, move_x, move_y):
        """Draw debug information on screen"""
        info = [
            f"Delta: (DX:{target['dx']}, DY:{target.get('dy', 0)})",
            f"Move: (X:{move_x}, Y:{move_y})",
            f"Distance: {target['distance']:.1f}px",
            f"Confidence: {target.get('confidence', 0):.2f}",
        ]

        for i, text in enumerate(info):
            cv.putText(frame, text, (10, 30 + i * 30), cv.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
