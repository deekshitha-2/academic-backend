"""
Pydantic validation schemas for auth
"""
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr = Field(..., description="User's email address")
    full_name: str = Field(..., min_length=2, max_length=100)
    college: str = Field(..., min_length=2, max_length=200)
    usn: str = Field(..., min_length=5, max_length=20)
    scheme: str = Field(...)
    semester: int = Field(..., ge=1, le=8)
    branch: str = Field(...)


class UserRegister(UserBase):
    """User registration schema"""
    password: str = Field(..., min_length=8, max_length=72)
    confirm_password: str = Field(..., min_length=8, max_length=72)


class UserLogin(BaseModel):
    """User login schema"""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Token response schema"""
    access_token: str
    token_type: str = "bearer"


class UserResponse(UserBase):
    """User response schema"""
    id: Optional[str] = Field(None, alias="_id")
    is_active: bool
    created_at: datetime
    
    @field_validator("id", mode="before")
    @classmethod
    def convert_id(cls, v):
        if v is not None:
            return str(v)
        return v
    
    class Config:
        populate_by_name = True
        from_attributes = True
