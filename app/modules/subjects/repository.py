"""Subject repository for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, List, Any, Dict
from bson import ObjectId


class SubjectRepository:
    """Subject repository"""
    
    @staticmethod
    async def create_subject(db: AsyncIOMotorDatabase, name: str, code: str, description: Optional[str] = None) -> Dict[str, Any]:
        """Create subject"""
        subject = {
            "name": name,
            "code": code,
            "description": description
        }
        result = await db.subjects.insert_one(subject)
        subject["_id"] = result.inserted_id
        return subject
    
    @staticmethod
    async def get_subject(db: AsyncIOMotorDatabase, subject_id: str) -> Optional[Dict[str, Any]]:
        """Get subject by ID"""
        return await db.subjects.find_one({"_id": ObjectId(subject_id) if isinstance(subject_id, str) else subject_id})
    
    @staticmethod
    async def get_all_subjects(db: AsyncIOMotorDatabase) -> List[Dict[str, Any]]:
        """Get all subjects"""
        cursor = db.subjects.find({})
        return await cursor.to_list(length=100)
    
    @staticmethod
    async def update_subject(db: AsyncIOMotorDatabase, subject_id: str, **update_data) -> Optional[Dict[str, Any]]:
        """Update subject"""
        await db.subjects.update_one(
            {"_id": ObjectId(subject_id) if isinstance(subject_id, str) else subject_id},
            {"$set": update_data}
        )
        return await SubjectRepository.get_subject(db, subject_id)
    
    @staticmethod
    async def delete_subject(db: AsyncIOMotorDatabase, subject_id: str) -> bool:
        """Delete subject"""
        await db.subjects.delete_one({"_id": ObjectId(subject_id) if isinstance(subject_id, str) else subject_id})
        return True
