from typing import Optional, Dict, Any
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId


class UserRepository:
    """User repository for MongoDB operations"""
    
    @staticmethod
    async def create_user(db: AsyncIOMotorDatabase, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create new user"""
        result = await db.users.insert_one(user_data)
        user_data["_id"] = result.inserted_id
        return user_data
    
    @staticmethod
    async def get_user_by_email(db: AsyncIOMotorDatabase, email: str) -> Optional[Dict[str, Any]]:
        """Get user by email"""
        return await db.users.find_one({"email": email.lower()})
    
    @staticmethod
    async def get_user_by_usn(db: AsyncIOMotorDatabase, usn: str) -> Optional[Dict[str, Any]]:
        """Get user by USN"""
        return await db.users.find_one({"usn": usn})
    
    @staticmethod
    async def get_user_by_id(db: AsyncIOMotorDatabase, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user by ID"""
        return await db.users.find_one({"_id": ObjectId(user_id) if isinstance(user_id, str) else user_id})
    
    @staticmethod
    async def update_user(db: AsyncIOMotorDatabase, user_id: str, update_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Update user"""
        obj_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        await db.users.update_one({"_id": obj_id}, {"$set": update_data})
        return await UserRepository.get_user_by_id(db, obj_id)
    
    @staticmethod
    async def delete_user(db: AsyncIOMotorDatabase, user_id: str) -> bool:
        """Delete user"""
        obj_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        result = await db.users.delete_one({"_id": obj_id})
        return result.deleted_count > 0
