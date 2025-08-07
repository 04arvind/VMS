from fastapi import APIRouter
from src.services.videoStream import results

router = APIRouter()

@router.get("/results")

def get_results():
     """
     Returns the latest detection results from memory.
     """
     return {"latest_results": results}