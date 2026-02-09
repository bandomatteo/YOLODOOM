import cv2 as cv
import numpy as np
from .base_detector import BaseDetector

class MatchTemplateDetector(BaseDetector):
    def __init__(self, template, confidence_threshold, scales):
        super().__init__(confidence_threshold=confidence_threshold)

        self.template = template
        self.scales = scales

    def detect(self, frame):
        frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        matches = []

        for scale in self.scales:
            # Resize template
            new_w = int(self.template.shape[1] * scale)
            new_h = int(self.template.shape[0] * scale)

            if new_w <= 0 or new_h <= 0:
                break
            if new_w > frame.shape[1] or new_h > frame.shape[0]:
                print(f"Scale {scale}: Too large ({new_w}x{new_h}) for source ({frame.shape[1]}x{frame.shape[0]})")
                break

            resized_template = cv.resize(self.template, (new_w, new_h))

            # Template matching
            result = cv.matchTemplate(frame, resized_template, cv.TM_CCOEFF_NORMED)

            loc = np.where(result >= self.confidence_threshold)  # (y, x) - (rows, cols)
            rows = loc[0]  # y  - rows
            cols = loc[1]  # x  - cols
            for point_row, point_col in zip(rows, cols):
                conf = result[point_row, point_col]  # (y, x)
                matches.append(
                    {
                        "scale": scale,
                        "top_left": (int(point_col), int(point_row)),  # (x, y)
                        "width": new_w,
                        "height": new_h,
                        "conf": float(conf),
                    }
                )

        if not matches:
            return []

        # Convert matches to rectangles format for groupRectangles
        rectangles_list = self.grouping_rectangles(matches)

        # Convert back to matches format
        final_matches = self.convert_from_rectangles_to_matches(rectangles_list)

        return final_matches

    def convert_from_rectangles_to_matches(self, rectangles_list):
        """Converts a list of rectangles in (x, y, w, h) format to match dictionaries."""
        final_matches = []

        # If numpy array, iterate rows; if list, iterate items
        for rect in rectangles_list:
            x, y, w, h = int(rect[0]), int(rect[1]), int(rect[2]), int(rect[3])
            final_matches.append(
                {
                    "top_left": (x, y),
                    "width": w,
                    "height": h,
                    "conf": 0.0,  # Confidence info is lost during grouping
                    "scale": 0.0,  # Scale info is lost during grouping
                }
            )
        return final_matches

    def grouping_rectangles(self, matches):
        """
        Groups overlapping rectangles and returns the grouped rectangles in (x, y, w, h) format.
        """  
        rectangles = []
        # groupRectangles expects a list of [x, y, w, h]
        for match in matches:
            x, y = match["top_left"]
            w, h = match["width"], match["height"]
            # append twice so single detections are not discarded (common trick)
            rectangles.append([int(x), int(y), int(w), int(h)])
            rectangles.append([int(x), int(y), int(w), int(h)])

        if not rectangles:
            return []

        # Now we group overlapping rectangle detections
        grouped_rectangles, _ = cv.groupRectangles(rectangles, groupThreshold=1, eps=0.2)

        # If no rectangles remain after grouping, return an empty list
        if grouped_rectangles is None or len(grouped_rectangles) == 0:
            return []

        return grouped_rectangles.tolist()

    def draw_detections(self, frame, detections):
        """Draws rectangles on the frame for each detection in the detections list."""
        for det in detections:
            top_left = det["top_left"]
            w, h = det["width"], det["height"]
            bottom_right = (top_left[0] + w, top_left[1] + h)
            cv.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)
        return frame
    
    def draw_closest_enemy(self, frame, detection):
        """Draw a red rectangle around the closest enemy"""
        return frame, None
