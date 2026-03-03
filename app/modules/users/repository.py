"""User repository for MongoDB"""
from typing import Optional, Any, Dict
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime
from bson import ObjectId


class UserProfileRepository:
    """User profile repository"""
    
    @staticmethod
    async def create_profile(db: AsyncIOMotorDatabase, user_id: str) -> Dict[str, Any]:
        """Create user profile"""
        profile = {
            "user_id": ObjectId(user_id) if isinstance(user_id, str) else user_id,
            "bio": "",
            "avatar_url": "",
            "total_points": 0,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        result = await db.user_profiles.insert_one(profile)
        profile["_id"] = result.inserted_id
        return profile
    
    @staticmethod
    async def get_profile(db: AsyncIOMotorDatabase, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user profile"""
        return await db.user_profiles.find_one({"user_id": ObjectId(user_id) if isinstance(user_id, str) else user_id})
    
    @staticmethod
    async def update_profile(db: AsyncIOMotorDatabase, user_id: str, **update_data) -> Optional[Dict[str, Any]]:
        """Update user profile"""
        update_data["updated_at"] = datetime.utcnow()
        await db.user_profiles.update_one(
            {"user_id": ObjectId(user_id) if isinstance(user_id, str) else user_id},
            {"$set": update_data}
        )
        return await UserProfileRepository.get_profile(db, user_id)
