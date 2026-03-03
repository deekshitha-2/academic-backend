"""Career service for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, Dict, Any
from bson import ObjectId
from datetime import datetime


class CareerService:
    """Career readiness service"""
    
    @staticmethod
    async def get_or_create_career_score(db: AsyncIOMotorDatabase, user_id: str) -> Dict[str, Any]:
        """Get or create career score"""
        obj_user_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        score = await db.career_scores.find_one({"user_id": obj_user_id})
        if not score:
            score = {
                "user_id": obj_user_id,
                "technical_score": 0.0,
                "soft_skills_score": 0.0,
                "domain_knowledge_score": 0.0,
                "overall_score": 0.0,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            }
            result = await db.career_scores.insert_one(score)
            score["_id"] = result.inserted_id
        return score
    
    @staticmethod
    async def calculate_career_score(db: AsyncIOMotorDatabase, user_id: str) -> Dict[str, Any]:
        """Calculate career readiness score based on user activities"""
        score_doc = await CareerService.get_or_create_career_score(db, user_id)
        
        # Scoring logic placeholder (as per original code)
        technical_score = 0.0
        soft_skills_score = 0.0
        domain_knowledge_score = 0.0
        
        overall_score = (technical_score + soft_skills_score + domain_knowledge_score) / 3 if any([technical_score, soft_skills_score, domain_knowledge_score]) else 0.0
        
        update_data = {
            "technical_score": technical_score,
            "soft_skills_score": soft_skills_score,
            "domain_knowledge_score": domain_knowledge_score,
            "overall_score": overall_score,
            "updated_at": datetime.utcnow()
        }
        
        await db.career_scores.update_one(
            {"_id": score_doc["_id"]},
            {"$set": update_data}
        )
        
        return await db.career_scores.find_one({"_id": score_doc["_id"]})
    
    @staticmethod
    async def get_career_score(db: AsyncIOMotorDatabase, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user career score"""
        return await CareerService.get_or_create_career_score(db, user_id)
