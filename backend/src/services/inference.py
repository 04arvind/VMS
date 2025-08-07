from src.models.detection import detect_objects
from src.models.defect import analyze_defects

def run_inference(frame):
    """
    Runs all AI models on a single frame/image.
    Returns combined results.
    
    """
    detection_result = detect_objects(frame)
    defect_result = analyze_defects(frame)

    return {
        "detection": detection_result,
        "defect_analysis": defect_result
    }