import json
import os
from config import OUTPUT_FOLDER

def save_result(file_name, result):
    """
    Save the AI results to a JSON file in the OUTPUT_FOLDER.
    file_name: name of the video/image file
    """
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    output_path = os.path.join(OUTPUT_FOLDER, f"{file_name}.json")

    with open(output_path, "w") as f:
        json.dump(result, f)

    return output_path
