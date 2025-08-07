from fastapi import APIRouter
from config import UPLOAD_FOLDER
import os

router = APIRouter()

@router.get("/streams")
def get_streams():
    """
    Returns a list of uploaded files(treated as active streams).
    """
    files = os.listdir(UPLOAD_FOLDER)
    return {"active_streams": files}