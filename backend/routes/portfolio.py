
from fastapi import APIRouter

router = APIRouter(prefix="/portfolio")

@router.post("/upload")
def upload_portfolio(data: dict):
    return {
        "status": "uploaded",
        "analysis": "Diversify portfolio, reduce risk"
    }
