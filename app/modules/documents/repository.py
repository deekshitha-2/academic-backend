"""Document repository for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import List, Dict, Any, Optional
from bson import ObjectId
from datetime import datetime


class DocumentRepository:
    """Document repository"""
    
    @staticmethod
    async def create_document(db: AsyncIOMotorDatabase, user_id: str, file_name: str, file_path: str, file_type: str, file_size: str) -> Dict[str, Any]:
        """Create document"""
        doc = {
            "user_id": ObjectId(user_id) if isinstance(user_id, str) else user_id,
            "file_name": file_name,
            "file_path": file_path,
            "file_type": file_type,
            "file_size": file_size,
            "created_at": datetime.utcnow()
        }
        result = await db.documents.insert_one(doc)
        doc["_id"] = result.inserted_id
        return doc
    
    @staticmethod
    async def get_user_documents(db: AsyncIOMotorDatabase, user_id: str) -> List[Dict[str, Any]]:
        """Get user documents"""
        cursor = db.documents.find({"user_id": ObjectId(user_id) if isinstance(user_id, str) else user_id})
        return await cursor.to_list(length=100)
    
    @staticmethod
    async def delete_document(db: AsyncIOMotorDatabase, doc_id: str) -> bool:
        """Delete document"""
        await db.documents.delete_one({"_id": ObjectId(doc_id) if isinstance(doc_id, str) else doc_id})
        return True
