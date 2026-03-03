"""
HTTP endpoints for auth module using MongoDB
"""
from fastapi import APIRouter, Depends, status
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.modules.auth.schemas import UserRegister, UserLogin, TokenResponse, UserResponse
from app.modules.auth.service import AuthService
from app.infrastructure.database import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/register", 
    response_model=UserResponse, 
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Create a new user account with the provided details including USN and academic info."
)
async def register(user_data: UserRegister, db: AsyncIOMotorDatabase = Depends(get_db)):
    """Register new user"""
    user = await AuthService.register_user(db, user_data)
    return user


@router.post(
    "/login", 
    response_model=TokenResponse,
    summary="Login user",
    description="Authenticate user with email and password to receive a JWT access token."
)
async def login(credentials: UserLogin, db: AsyncIOMotorDatabase = Depends(get_db)):
    """Login user"""
    user = await AuthService.authenticate_user(db, credentials.email, credentials.password)
    tokens = AuthService.create_access_token(user["_id"])
    return tokens
