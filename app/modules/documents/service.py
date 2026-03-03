"""Document service for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.documents.repository import DocumentRepository
from app.infrastructure.storage import storage_client
from bson import ObjectId


class DocumentService:
    """Document service"""
    
    @staticmethod
    async def upload_document(db: AsyncIOMotorDatabase, user_id: str, file_name: str, file_data: bytes, file_type: str):
        """Upload document"""
        # Upload to MinIO
        object_name = f"{user_id}/{file_name}"
        from io import BytesIO
        file_size = len(file_data)
        storage_client.upload_object(object_name, BytesIO(file_data), file_size, file_type)
        
        # Save to database
        doc = await DocumentRepository.create_document(db, user_id, file_name, object_name, file_type, str(file_size))
        return doc
    
    @staticmethod
    async def get_user_documents(db: AsyncIOMotorDatabase, user_id: str):
        """Get user documents"""
        return await DocumentRepository.get_user_documents(db, user_id)
    
    @staticmethod
    async def delete_document(db: AsyncIOMotorDatabase, user_id: str, doc_id: str):
        """Delete document"""
        # Note: In MongoDB, we usually use _id
        obj_doc_id = ObjectId(doc_id) if isinstance(doc_id, str) else doc_id
        obj_user_id = ObjectId(user_id) if isinstance(user_id, str) else user_id
        
        doc = await db.documents.find_one({"_id": obj_doc_id, "user_id": obj_user_id})
        if doc:
            storage_client.delete_file(doc["file_path"])
            await DocumentRepository.delete_document(db, doc_id)
        return doc is not None
