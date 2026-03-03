"""
Rate limiting middleware with Redis
"""
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from app.infrastructure.redis import redis_client
from app.core.config import settings
from app.core.logger import logger


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Rate limiting middleware"""
    
    async def dispatch(self, request: Request, call_next):
        """Process request with rate limiting"""
        if not settings.RATE_LIMIT_ENABLED:
            return await call_next(request)
        
        # Get client IP
        client_ip = request.client.host if request.client else "unknown"
        key = f"rate_limit:{client_ip}"
        
        # Get current request count
        current = redis_client.get(key) or 0
        
        if current >= settings.RATE_LIMIT_REQUESTS:
            logger.warning(f"Rate limit exceeded for {client_ip}")
            return JSONResponse(
                status_code=429,
                content={"detail": "Too many requests"}
            )
        
        # Increment counter
        redis_client.set(key, current + 1, settings.RATE_LIMIT_PERIOD)
        
        return await call_next(request)
