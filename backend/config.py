import os

# Base path for all src-level folders
SRC_PATH = "src"

# Data paths
UPLOAD_FOLDER = os.path.join(SRC_PATH, "data", "uploads")
OUTPUT_FOLDER = os.path.join(SRC_PATH, "data", "outputs")

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
