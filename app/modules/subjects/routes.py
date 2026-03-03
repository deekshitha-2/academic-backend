"""Subject routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.subjects.schemas import SubjectCreate, SubjectUpdate, SubjectResponse
from app.modules.subjects.service import SubjectService
from app.infrastructure.database import get_db
from typing import List

router = APIRouter()


@router.post("", response_model=SubjectResponse)
async def create_subject(data: SubjectCreate, db: AsyncIOMotorDatabase = Depends(get_db)):
    """Create subject"""
    subject = await SubjectService.create_subject(db, data.name, data.code, data.description)
    return subject


@router.get("", response_model=List[SubjectResponse])
async def get_subjects(db: AsyncIOMotorDatabase = Depends(get_db)):
    """Get all subjects"""
    subjects = await SubjectService.get_all_subjects(db)
    return subjects


@router.get("/{subject_id}", response_model=SubjectResponse)
async def get_subject(subject_id: str, db: AsyncIOMotorDatabase = Depends(get_db)):
    """Get subject by ID"""
    subject = await SubjectService.get_subject(db, subject_id)
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return subject


@router.put("/{subject_id}", response_model=SubjectResponse)
async def update_subject(subject_id: str, data: SubjectUpdate, db: AsyncIOMotorDatabase = Depends(get_db)):
    """Update subject"""
    subject = await SubjectService.update_subject(db, subject_id, **data.dict(exclude_unset=True))
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found")
    return subject


@router.delete("/{subject_id}")
async def delete_subject(subject_id: str, db: AsyncIOMotorDatabase = Depends(get_db)):
    """Delete subject"""
    await SubjectService.delete_subject(db, subject_id)
    return {"detail": "Subject deleted"}
