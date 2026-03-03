"""Dashboard service for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId


class DashboardService:
    """Dashboard service"""
    
    @staticmethod
    async def get_user_dashboard(db: AsyncIOMotorDatabase, user_id: str):
        """Get user dashboard"""
        # Note: MongoDB ObjectIds
        obj_user_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        
        # Get user profile (using user_profiles collection as standardized)
        profile = await db.user_profiles.find_one({"user_id": obj_user_id})
        
        # Get exam statistics from exam_attempts
        cursor = db.exam_attempts.find({"user_id": obj_user_id})
        attempts = await cursor.to_list(length=100)
        
        total_exams = len(attempts)
        passed_exams = len([a for a in attempts if a.get("passed", False)])
        failed_exams = total_exams - passed_exams
        
        avg_score = 0
        if attempts:
            avg_score = sum([a.get("score", 0) for a in attempts]) / len(attempts)
        
        return {
            "total_points": profile.get("total_points", 0) if profile else 0,
            "exam_statistics": {
                "total_exams_taken": total_exams,
                "exams_passed": passed_exams,
                "exams_failed": failed_exams,
                "average_score": round(avg_score, 2)
            },
            "recent_activities": []  # TODO: Implement recent activities
        }
