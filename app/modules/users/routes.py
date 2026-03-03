"""User routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from .schemas import UserProfileResponse, UserProfileUpdate
from .service import UserService
from app.infrastructure.database import get_db
from app.core.dependencies import get_current_user

router = APIRouter()


@router.get("/me", response_model=UserProfileResponse)
async def get_profile(
    current_user: dict = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Get current user profile"""
    user_id = current_user.get("sub")
    profile = await UserService.get_user_profile(db, user_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile


@router.put("/me", response_model=UserProfileResponse)
async def update_profile(
    data: UserProfileUpdate,
    current_user: dict = Depends(get_current_user),
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Update current user profile"""
    user_id = current_user.get("sub")
    profile = await UserService.update_user_profile(db, user_id, **data.dict(exclude_unset=True))
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile
