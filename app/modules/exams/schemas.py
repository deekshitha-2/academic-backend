"""Exam schemas"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class QuestionCreate(BaseModel):
    """Create question"""
    question_text: str
    question_type: str = "multiple_choice"
    options: Optional[Dict[str, str]] = None
    correct_answer: str
    marks: int = 1


class QuestionResponse(BaseModel):
    """Question response (without answer)"""
    id: str = Field(..., alias="_id")
    exam_id: str
    question_text: str
    question_type: str
    options: Optional[Dict[str, str]] = None
    marks: int
    
    class Config:
        populate_by_name = True
        from_attributes = True


class ExamCreate(BaseModel):
    """Create exam"""
    subject_id: str
    title: str
    description: Optional[str] = None
    duration_minutes: Optional[int] = None
    passing_score: float = 60.0


class ExamResponse(BaseModel):
    """Exam response"""
    id: str = Field(..., alias="_id")
    subject_id: str
    title: str
    description: Optional[str] = None
    total_questions: int
    duration_minutes: Optional[int] = None
    passing_score: float
    created_at: datetime
    
    class Config:
        populate_by_name = True
        from_attributes = True


class ResponseCreate(BaseModel):
    """Create response"""
    question_id: str
    answer: str


class ResponseResponse(BaseModel):
    """Response response"""
    id: str = Field(..., alias="_id")
    question_id: str
    answer: str
    is_correct: bool
    marks_obtained: float
    
    class Config:
        populate_by_name = True
        from_attributes = True


class ExamAttemptResponse(BaseModel):
    """Exam attempt response"""
    id: str = Field(..., alias="_id")
    user_id: str
    exam_id: str
    score: float
    passed: bool
    started_at: datetime
    completed_at: Optional[datetime] = None
    
    class Config:
        populate_by_name = True
        from_attributes = True
