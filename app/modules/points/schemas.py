"""Points schemas"""
from pydantic import BaseModel, Field
from datetime import datetime


class PointsTransactionResponse(BaseModel):
    """Points transaction response"""
    id: str = Field(..., alias="_id")
    user_id: str
    points: int
    reason: str
    created_at: datetime
    
    class Config:
        populate_by_name = True
        from_attributes = True
