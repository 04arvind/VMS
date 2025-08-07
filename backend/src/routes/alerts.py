from fastapi import APIRouter
from src.services.videoStream import results

router = APIRouter()

@router.get("/alerts")
def get_alerts():
    """
    Returns only important alerts (e.g., person detected with high confidence).
    """
    alerts = {}
    for key, res in results.items():
        if res.get("detection") and res["detection"]["object"] == "person" and res["detection"]["confidence"] > 0.8:
            alerts[key] = res
    return {"alerts": alerts}
