"""Career schemas"""
from pydantic import BaseModel, Field
from datetime import datetime


class CareerScoreResponse(BaseModel):
    """Career score response"""
    id: str = Field(..., alias="_id")
    user_id: str
    overall_score: float
    technical_score: float
    soft_skills_score: float
    domain_knowledge_score: float
    updated_at: datetime
    
    class Config:
        populate_by_name = True
        from_attributes = True
