"""
Application logging configuration
"""
import logging
import logging.handlers
from pathlib import Path
from app.core.config import settings

# Create logs directory
LOGS_DIR = Path("logs")
LOGS_DIR.mkdir(exist_ok=True)

# Configure logger
logger = logging.getLogger("academic_api")
logger.setLevel(logging.DEBUG if settings.DEBUG else logging.INFO)

# File handler
file_handler = logging.handlers.RotatingFileHandler(
    LOGS_DIR / "app.log",
    maxBytes=10485760,  # 10MB
    backupCount=5
)
file_handler.setLevel(logging.DEBUG)

# Console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG if settings.DEBUG else logging.INFO)

# Formatter
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)
