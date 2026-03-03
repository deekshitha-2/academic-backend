"""Exam repository for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, List, Any, Dict
from bson import ObjectId
from datetime import datetime


class ExamRepository:
    """Exam repository"""
    
    @staticmethod
    async def create_exam(db: AsyncIOMotorDatabase, subject_id: str, title: str, description: str = None, duration_minutes: int = None) -> Dict[str, Any]:
        """Create exam"""
        exam = {
            "subject_id": ObjectId(subject_id) if isinstance(subject_id, str) else subject_id,
            "title": title,
            "description": description,
            "duration_minutes": duration_minutes,
            "total_questions": 0,
            "created_at": datetime.utcnow()
        }
        result = await db.exams.insert_one(exam)
        exam["_id"] = result.inserted_id
        return exam
    
    @staticmethod
    async def get_exam(db: AsyncIOMotorDatabase, exam_id: str) -> Optional[Dict[str, Any]]:
        """Get exam"""
        return await db.exams.find_one({"_id": ObjectId(exam_id) if isinstance(exam_id, str) else exam_id})
    
    @staticmethod
    async def get_all_exams(db: AsyncIOMotorDatabase) -> List[Dict[str, Any]]:
        """Get all exams"""
        cursor = db.exams.find({})
        return await cursor.to_list(length=100)


class QuestionRepository:
    """Question repository"""
    
    @staticmethod
    async def create_question(db: AsyncIOMotorDatabase, exam_id: str, question_text: str, correct_answer: str, **kwargs) -> Dict[str, Any]:
        """Create question"""
        question = {
            "exam_id": ObjectId(exam_id) if isinstance(exam_id, str) else exam_id,
            "question_text": question_text,
            "correct_answer": correct_answer,
            **kwargs,
            "created_at": datetime.utcnow()
        }
        result = await db.questions.insert_one(question)
        question["_id"] = result.inserted_id
        return question
    
    @staticmethod
    async def get_exam_questions(db: AsyncIOMotorDatabase, exam_id: str) -> List[Dict[str, Any]]:
        """Get exam questions"""
        cursor = db.questions.find({"exam_id": ObjectId(exam_id) if isinstance(exam_id, str) else exam_id})
        return await cursor.to_list(length=100)


class ExamAttemptRepository:
    """Exam attempt repository"""
    
    @staticmethod
    async def create_attempt(db: AsyncIOMotorDatabase, user_id: str, exam_id: str) -> Dict[str, Any]:
        """Create exam attempt"""
        attempt = {
            "user_id": ObjectId(user_id) if isinstance(user_id, str) else user_id,
            "exam_id": ObjectId(exam_id) if isinstance(exam_id, str) else exam_id,
            "score": 0,
            "passed": False,
            "started_at": datetime.utcnow(),
            "completed_at": None
        }
        result = await db.exam_attempts.insert_one(attempt)
        attempt["_id"] = result.inserted_id
        return attempt
    
    @staticmethod
    async def get_attempt(db: AsyncIOMotorDatabase, attempt_id: str) -> Optional[Dict[str, Any]]:
        """Get attempt"""
        return await db.exam_attempts.find_one({"_id": ObjectId(attempt_id) if isinstance(attempt_id, str) else attempt_id})


class ResponseRepository:
    """Response repository"""
    
    @staticmethod
    async def create_response(db: AsyncIOMotorDatabase, attempt_id: str, question_id: str, answer: str) -> Dict[str, Any]:
        """Create response"""
        response = {
            "attempt_id": ObjectId(attempt_id) if isinstance(attempt_id, str) else attempt_id,
            "question_id": ObjectId(question_id) if isinstance(question_id, str) else question_id,
            "answer": answer,
            "created_at": datetime.utcnow()
        }
        result = await db.responses.insert_one(response)
        response["_id"] = result.inserted_id
        return response
    
    @staticmethod
    async def get_attempt_responses(db: AsyncIOMotorDatabase, attempt_id: str) -> List[Dict[str, Any]]:
        """Get attempt responses"""
        cursor = db.responses.find({"attempt_id": ObjectId(attempt_id) if isinstance(attempt_id, str) else attempt_id})
        return await cursor.to_list(length=100)
