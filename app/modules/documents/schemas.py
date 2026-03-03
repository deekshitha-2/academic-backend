"""Document schemas"""
from pydantic import BaseModel, Field
from datetime import datetime


class DocumentUpload(BaseModel):
    """Upload document"""
    file_name: str


class DocumentResponse(BaseModel):
    """Document response"""
    id: str = Field(..., alias="_id")
    user_id: str
    file_name: str
    file_type: str
    file_size: str
    created_at: datetime
    
    class Config:
        populate_by_name = True
        from_attributes = True
