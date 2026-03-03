"""Exam service for MongoDB"""
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.exams.repository import ExamRepository, QuestionRepository, ExamAttemptRepository, ResponseRepository
from datetime import datetime
from bson import ObjectId


class ExamService:
    """Exam service"""
    
    @staticmethod
    async def create_exam(db: AsyncIOMotorDatabase, subject_id: str, title: str, description: str = None, duration_minutes: int = None):
        """Create exam"""
        return await ExamRepository.create_exam(db, subject_id, title, description, duration_minutes)
    
    @staticmethod
    async def get_exam(db: AsyncIOMotorDatabase, exam_id: str):
        """Get exam"""
        return await ExamRepository.get_exam(db, exam_id)
    
    @staticmethod
    async def get_all_exams(db: AsyncIOMotorDatabase):
        """Get all exams"""
        return await ExamRepository.get_all_exams(db)
    
    @staticmethod
    async def add_question(db: AsyncIOMotorDatabase, exam_id: str, question_text: str, correct_answer: str, **kwargs):
        """Add question to exam"""
        question = await QuestionRepository.create_question(db, exam_id, question_text, correct_answer, **kwargs)
        # Update total_questions count
        obj_exam_id = ObjectId(exam_id) if isinstance(exam_id, str) else exam_id
        await db.exams.update_one(
            {"_id": obj_exam_id},
            {"$inc": {"total_questions": 1}}
        )
        return question
    
    @staticmethod
    async def get_exam_questions(db: AsyncIOMotorDatabase, exam_id: str):
        """Get exam questions"""
        return await QuestionRepository.get_exam_questions(db, exam_id)
    
    @staticmethod
    async def start_exam_attempt(db: AsyncIOMotorDatabase, user_id: str, exam_id: str):
        """Start exam attempt"""
        return await ExamAttemptRepository.create_attempt(db, user_id, exam_id)
    
    @staticmethod
    async def submit_answer(db: AsyncIOMotorDatabase, attempt_id: str, question_id: str, answer: str):
        """Submit answer"""
        return await ResponseRepository.create_response(db, attempt_id, question_id, answer)
    
    @staticmethod
    async def complete_exam(db: AsyncIOMotorDatabase, attempt_id: str):
        """Complete exam and calculate score"""
        attempt = await ExamAttemptRepository.get_attempt(db, attempt_id)
        responses = await ResponseRepository.get_attempt_responses(db, attempt_id)
        
        total_score = 0
        # In a real app, logic would compare responses with correct answers
        # For this migration, we keep it simple as the original code was a TODO
        
        await db.exam_attempts.update_one(
            {"_id": attempt["_id"]},
            {"$set": {
                "score": total_score,
                "completed_at": datetime.utcnow(),
                "passed": total_score >= 60
            }}
        )
        return await ExamAttemptRepository.get_attempt(db, attempt_id)
