"""Dashboard routes"""
from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.dashboard.schemas import UserDashboard
from app.modules.dashboard.service import DashboardService
from app.infrastructure.database import get_db
from app.core.dependencies import get_current_user

router = APIRouter()


@router.get("/me", response_model=UserDashboard)
async def get_dashboard(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get user dashboard"""
    user_id = current_user.get("sub")
    dashboard = await DashboardService.get_user_dashboard(db, user_id)
    return dashboard
