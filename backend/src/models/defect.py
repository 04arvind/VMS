import random

def analyze_defects(frame):
    """
    Dummy defect analysis model.
    Replace with your real defect detection model later.
    """
    possible_defects = ["scratch","movement", "dent", "crack", "none"]
    return {
        "defect": random.choice(possible_defects),
        "confidence": round(random.uniform(0.5, 1.0), 2)
    }
