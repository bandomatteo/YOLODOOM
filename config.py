MODEL_CONFIGS = {
    "roboflow": {
        "model_path": "model/yolo_roboflow.pt",
        "classes": None,  # All classes
        "confidence": 0.3,
        "description": "Model trained on Roboflow dataset - all classes"
    },
    "cocodoom": {
        "model_path": "model/yolo_cocodoom.pt",
        "classes": [0, 10],   # 0 = possessed, 1 = shotguy, 10 = troop
        "confidence": 0.3,
        "description": "Model trained on CocoDoom dataset - specific enemies only"
    }
}