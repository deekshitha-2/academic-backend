"""User schemas"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


from pydantic import BaseModel, Field


class UserProfileUpdate(BaseModel):
    """Update user profile"""
    bio: Optional[str] = None
    avatar_url: Optional[str] = None


class UserProfileResponse(BaseModel):
    """User profile response"""
    id: str = Field(..., alias="_id")
    user_id: str
    bio: Optional[str] = None
    avatar_url: Optional[str] = None
    total_points: int
    created_at: datetime
    
    class Config:
        populate_by_name = True
        from_attributes = True
