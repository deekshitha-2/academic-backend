"""Points routes"""
from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.points.schemas import PointsTransactionResponse
from app.modules.points.service import PointsService
from app.infrastructure.database import get_db
from app.core.dependencies import get_current_user
from typing import List

router = APIRouter()


@router.get("/me", response_model=int)
async def get_user_points(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get user total points"""
    user_id = current_user.get("sub")
    points = await PointsService.get_user_points(db, user_id)
    return points


@router.get("/me/history", response_model=List[PointsTransactionResponse])
async def get_points_history(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get user points history"""
    user_id = current_user.get("sub")
    history = await PointsService.get_points_history(db, user_id)
    return history
