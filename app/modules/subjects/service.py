"""Subject service for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.subjects.repository import SubjectRepository


class SubjectService:
    """Subject service"""
    
    @staticmethod
    async def create_subject(db: AsyncIOMotorDatabase, name: str, code: str, description: str = None):
        """Create subject"""
        return await SubjectRepository.create_subject(db, name, code, description)
    
    @staticmethod
    async def get_subject(db: AsyncIOMotorDatabase, subject_id: str):
        """Get subject"""
        return await SubjectRepository.get_subject(db, subject_id)
    
    @staticmethod
    async def get_all_subjects(db: AsyncIOMotorDatabase):
        """Get all subjects"""
        return await SubjectRepository.get_all_subjects(db)
    
    @staticmethod
    async def update_subject(db: AsyncIOMotorDatabase, subject_id: str, **update_data):
        """Update subject"""
        return await SubjectRepository.update_subject(db, subject_id, **update_data)
    
    @staticmethod
    async def delete_subject(db: AsyncIOMotorDatabase, subject_id: str):
        """Delete subject"""
        return await SubjectRepository.delete_subject(db, subject_id)
