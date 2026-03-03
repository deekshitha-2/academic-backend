"""
FastAPI dependency injection
"""
from fastapi import Request, HTTPException, status


async def get_current_user(request: Request) -> dict:
    """Get current user from request state (populated by AuthMiddleware)"""
    user = getattr(request.state, "user", None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )
    return user
