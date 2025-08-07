import cv2
import os
from src.services.inference import run_inference
from src.services.storage import save_result

results = {}  # It will store latest result in memory

def process_uploaded_file(file_path):
    """
    Porcess a single uploaded video or image file.
    
    """

    file_name = os.path.splitext(os.path.basename(file_path))[0]

    # if Its an image
    if file_path.lower().endswith(('.png','.jpg','.jpeg')):
        frame = cv2.imread(file_path)
        detections  = run_inference(frame)
        results[file_name] = detections
        save_result(file_name, detections)

    # if Its a video
    else:
        cap = cv2.VideoCapture(file_path)
        frame_count = 0
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            
            detection = run_inference(frame)
            results[f"{file_name}_frame_{frame_count}"] = detection
            save_result(f"{file_name}_frame_{frame_count}", detection)
            frame_count += 1
        
        cap.release()
