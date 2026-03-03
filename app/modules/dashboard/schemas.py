"""Dashboard schemas"""
from pydantic import BaseModel
from typing import List, Dict, Any


class ExamStatistics(BaseModel):
    """Exam statistics"""
    total_exams_taken: int
    exams_passed: int
    exams_failed: int
    average_score: float


class UserDashboard(BaseModel):
    """User dashboard"""
    total_points: int
    exam_statistics: ExamStatistics
    recent_activities: List[Dict[str, Any]]
