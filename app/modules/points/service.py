"""Points service for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime
from bson import ObjectId


class PointsService:
    """Points service for gamification"""
    
    @staticmethod
    async def add_points(db: AsyncIOMotorDatabase, user_id: str, points: int, reason: str = None):
        """Add points to user"""
        obj_user_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        transaction = {
            "user_id": obj_user_id,
            "points": points,
            "reason": reason,
            "created_at": datetime.utcnow()
        }
        await db.points_transactions.insert_one(transaction)
        
        # Update user profile total points
        await db.user_profiles.update_one(
            {"user_id": obj_user_id},
            {"$inc": {"total_points": points}, "$set": {"updated_at": datetime.utcnow()}}
        )
        return transaction
    
    @staticmethod
    async def get_user_points(db: AsyncIOMotorDatabase, user_id: str):
        """Get user total points"""
        obj_user_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        profile = await db.user_profiles.find_one({"user_id": obj_user_id})
        return profile.get("total_points", 0) if profile else 0
    
    @staticmethod
    async def get_points_history(db: AsyncIOMotorDatabase, user_id: str):
        """Get user points history"""
        obj_user_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        cursor = db.points_transactions.find({"user_id": obj_user_id})
        return await cursor.to_list(length=100)
