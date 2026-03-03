"""
FastAPI application factory
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.middleware.auth_middleware import AuthMiddleware
from app.middleware.rate_limit import RateLimitMiddleware
from app.modules.auth.routes import router as auth_router
from app.modules.users.routes import router as users_router
from app.modules.subjects.routes import router as subjects_router
from app.modules.exams.routes import router as exams_router
from app.modules.documents.routes import router as documents_router
from app.modules.dashboard.routes import router as dashboard_router
from app.modules.points.routes import router as points_router
from app.modules.career.routes import router as career_router
from app.infrastructure.database import init_db, close_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    # Startup: Initialize MongoDB
    await init_db()
    yield
    # Shutdown: Close MongoDB connection
    await close_db()


def create_app() -> FastAPI:
    """Create and configure FastAPI application"""
    app = FastAPI(
        title="Academic Platform API",
        description="Backend API for academic platform",
        version="1.0.0",
        lifespan=lifespan
    )
    
    # CORS Middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Auth Middleware
    app.add_middleware(AuthMiddleware)
    
    # Rate Limit Middleware
    app.add_middleware(RateLimitMiddleware)
    
    # Include routers
    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(users_router, prefix="/api/v1/users", tags=["users"])
    app.include_router(subjects_router, prefix="/api/v1/subjects", tags=["subjects"])
    app.include_router(exams_router, prefix="/api/v1/exams", tags=["exams"])
    app.include_router(documents_router, prefix="/api/v1/documents", tags=["documents"])
    app.include_router(dashboard_router, prefix="/api/v1/dashboard", tags=["dashboard"])
    app.include_router(points_router, prefix="/api/v1/points", tags=["points"])
    app.include_router(career_router, prefix="/api/v1/career", tags=["career"])
    
    @app.get("/")
    async def root():
        """Health check endpoint"""
        return {"message": "Academic Platform API is running"}
    
    @app.get("/health")
    async def health():
        """Health check endpoint"""
        return {"status": "healthy"}
    
    return app


app = create_app()
