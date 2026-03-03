"""
Business logic for auth module using MongoDB
"""
from datetime import timedelta, datetime
from typing import Optional, Dict, Any
from fastapi import HTTPException, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.auth.repository import UserRepository
from app.modules.auth.schemas import UserRegister
from app.core.security import PasswordHandler, JWTHandler


class AuthService:
    """Authentication service"""
    
    @staticmethod
    async def register_user(db: AsyncIOMotorDatabase, user_data: UserRegister) -> Dict[str, Any]:
        """Register new user with validation"""
        # Validate passwords match
        if user_data.password != user_data.confirm_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Passwords do not match"
            )
        
        # Check if email exists
        if await UserRepository.get_user_by_email(db, user_data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
            
        # Check if USN exists
        if await UserRepository.get_user_by_usn(db, user_data.usn):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="USN already registered"
            )
        
        # Hash password and create document
        hashed_password = PasswordHandler.hash_password(user_data.password)
        user_dict = {
            "full_name": user_data.full_name,
            "email": user_data.email.lower(),
            "hashed_password": hashed_password,
            "college": user_data.college,
            "usn": user_data.usn,
            "scheme": user_data.scheme,
            "semester": user_data.semester,
            "branch": user_data.branch,
            "is_active": True,
            "created_at": datetime.utcnow()
        }
        
        # Create user in database
        return await UserRepository.create_user(db, user_dict)
    
    @staticmethod
    async def authenticate_user(db: AsyncIOMotorDatabase, email: str, password: str) -> Dict[str, Any]:
        """Authenticate user"""
        user = await UserRepository.get_user_by_email(db, email)
        if not user or not PasswordHandler.verify_password(password, user["hashed_password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return user
    
    @staticmethod
    def create_access_token(user_id: str) -> Dict[str, str]:
        """Create access token only"""
        access_token = JWTHandler.create_token(
            data={"sub": str(user_id)},
            expires_delta=timedelta(minutes=30)
        )
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }
