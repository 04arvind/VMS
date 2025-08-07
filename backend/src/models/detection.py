import random

def detect_objects(frame):
    """
    Dummy object detection model.
    Later you can replace with YOLO or any real AI model.
    """
    possible_objects = ["person", "car", "dog", "none"]
    return {
        "object": random.choice(possible_objects),
        "confidence": round(random.uniform(0.5, 1.0), 2)
    }
