from fastapi import APIRouter
from app.services.insight_engine import generate_mock_insight

router = APIRouter()

@router.get("/health")
async def health():
    return {"status": "healthy"}

@router.get("/insights")
async def insights():
    return {
        "insights": generate_mock_insight()
    }
