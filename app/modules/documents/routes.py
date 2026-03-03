"""Document routes"""
from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.documents.schemas import DocumentResponse
from app.modules.documents.service import DocumentService
from app.infrastructure.database import get_db
from app.core.dependencies import get_current_user
from typing import List

router = APIRouter()


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...), 
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Upload document"""
    user_id = current_user.get("sub")
    contents = await file.read()
    doc = await DocumentService.upload_document(db, user_id, file.filename, contents, file.content_type)
    return doc


@router.get("", response_model=List[DocumentResponse])
async def get_documents(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get user documents"""
    user_id = current_user.get("sub")
    docs = await DocumentService.get_user_documents(db, user_id)
    return docs


@router.delete("/{doc_id}")
async def delete_document(
    doc_id: str, 
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Delete document"""
    user_id = current_user.get("sub")
    success = await DocumentService.delete_document(db, user_id, doc_id)
    if not success:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"detail": "Document deleted"}
