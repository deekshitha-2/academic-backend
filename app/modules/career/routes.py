"""Career routes"""
from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.career.schemas import CareerScoreResponse
from app.modules.career.service import CareerService
from app.infrastructure.database import get_db
from app.core.dependencies import get_current_user

router = APIRouter()


@router.get("/me", response_model=CareerScoreResponse)
async def get_career_score(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get user career score"""
    user_id = current_user.get("sub")
    score = await CareerService.get_career_score(db, user_id)
    return score


@router.post("/me/recalculate", response_model=CareerScoreResponse)
async def recalculate_career_score(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Recalculate career score"""
    user_id = current_user.get("sub")
    score = await CareerService.calculate_career_score(db, user_id)
    return score
