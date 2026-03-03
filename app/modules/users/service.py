"""User service"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.users.repository import UserProfileRepository


class UserService:
    """User service"""
    
    @staticmethod
    async def get_user_profile(db: AsyncIOMotorDatabase, user_id: str):
        """Get user profile"""
        return await UserProfileRepository.get_profile(db, user_id)
    
    @staticmethod
    async def update_user_profile(db: AsyncIOMotorDatabase, user_id: str, **update_data):
        """Update user profile"""
        return await UserProfileRepository.update_profile(db, user_id, **update_data)
