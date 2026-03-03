"""
JWT token validation middleware
"""
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from app.core.security import JWTHandler
from app.core.logger import logger
import re


class AuthMiddleware(BaseHTTPMiddleware):
    """Authentication middleware for JWT validation"""
    
    # Public endpoints that don't require authentication
    PUBLIC_ENDPOINTS = [
        r"^/api/v1/auth/login",
        r"^/api/v1/auth/register",
        r"^/health",
        r"^/$",
        r"^/docs",
        r"^/redoc",
        r"^/openapi.json",
    ]
    
    async def dispatch(self, request: Request, call_next):
        """Process request"""
        # Check if endpoint requires authentication
        if not self._requires_auth(request.url.path):
            return await call_next(request)
        
        # Get token from Authorization header
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            logger.warning(f"Missing or invalid Authorization header for {request.url.path}")
            return JSONResponse(
                status_code=401,
                content={"detail": "Missing or invalid Authorization header"}
            )
        
        token = auth_header.split(" ")[1]
        payload = JWTHandler.verify_token(token)
        
        if payload is None:
            logger.warning(f"Invalid token for {request.url.path}")
            return JSONResponse(
                status_code=401,
                content={"detail": "Invalid token"}
            )
        
        # Add user info to request state
        request.state.user = payload
        return await call_next(request)
    
    def _requires_auth(self, path: str) -> bool:
        """Check if endpoint requires authentication"""
        for public_endpoint in self.PUBLIC_ENDPOINTS:
            if re.match(public_endpoint, path):
                return False
        return True
