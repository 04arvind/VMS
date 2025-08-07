from fastapi import APIRouter, File, UploadFile
import os
from config import UPLOAD_FOLDER
from src.services.videoStream import process_uploaded_file

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path,"wb") as buffer:
        buffer.write(await file.read())

    process_uploaded_file(file_path)

    return {"message": "File uploaded and processing started", "filename": file.filename}