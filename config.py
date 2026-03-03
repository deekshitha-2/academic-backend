"""Development configuration"""
from app.core.config import Settings

DEBUG = True
DATABASE_URL = "postgresql://user:password@localhost/academic_db"
REDIS_URL = "redis://localhost:6379"
MINIO_ENDPOINT = "localhost:9000"
