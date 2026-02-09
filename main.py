import cv2 as cv
import numpy as np
import ctypes

# Aim controller
from controllers import AimController

# Detectors
from detectors import YOLODetector
from detectors import MatchTemplateDetector

# Window capture
from utils import WindowCapture
from utils.visualizer import Visualizer

# Utils
from utils import load_image

# Config
from config import MODEL_CONFIGS

def select_detector(mode, model_name="cocodoom"):
    if mode == "yolo":
        if model_name not in MODEL_CONFIGS:
            raise ValueError(f"Model  '{model_name}' not found. Available: {list(MODEL_CONFIGS.keys())}")

        config = MODEL_CONFIGS[model_name]
        detector = YOLODetector(
            model_path=config["model_path"], confidence_threshold=config["confidence"], classes=config["classes"]
        )
    elif mode == "template":
        template = load_image("images/enemies/imp/sprites/imp_face.png", grayscale=True)
        scales = np.linspace(0.1, 2, 7)
        detector = MatchTemplateDetector(template=template, confidence_threshold=0.4, scales=scales)
    else:
        raise ValueError('Mode must be "yolo" or "template"')
    return detector


def main(mode="yolo"):
    ctypes.windll.shcore.SetProcessDpiAwareness(2)

    window_name = "NameOfDOOMWindow"  # Change this to the title of your game window
    wincap = WindowCapture(window_name)

    aim_controller = AimController(smoothness=0.2, aim_threshold=10)
    detector = select_detector(mode, model_name="roboflow")

    # aim_controller.set_IDDQD()

    while True:
        frame = wincap.get_screenshot()
        detections = detector.detect(frame)
        frame = detector.draw_detections(frame, detections)
        frame, closest = detector.draw_closest_enemy(frame, detections)

        if closest is not None:
            aim_controller.move_crosshair_and_shoot(closest)

        center = (frame.shape[1] // 2, frame.shape[0] // 2)
        Visualizer.draw_crosshair(frame, center)

        cv.imshow("Doom Capture", frame)

        if cv.waitKey(1) == ord("q"):
            break

    cv.destroyAllWindows()


if __name__ == "__main__":
    main("yolo")
