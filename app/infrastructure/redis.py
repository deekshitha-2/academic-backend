"""
Redis client and caching utilities
"""
import redis
from typing import Optional, Any
import json
from app.core.config import settings
from app.core.logger import logger


class RedisClient:
    """Redis client wrapper"""
    
    def __init__(self, url: str = settings.REDIS_URL):
        """Initialize Redis client"""
        self.client = redis.from_url(url, decode_responses=True)
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        try:
            value = self.client.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            logger.error(f"Redis GET error: {e}")
            return None
    
    def set(self, key: str, value: Any, expire: int = settings.CACHE_EXPIRE_IN_SECONDS) -> bool:
        """Set value in cache"""
        try:
            self.client.setex(key, expire, json.dumps(value))
            return True
        except Exception as e:
            logger.error(f"Redis SET error: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """Delete key from cache"""
        try:
            self.client.delete(key)
            return True
        except Exception as e:
            logger.error(f"Redis DELETE error: {e}")
            return False
    
    def flush_all(self) -> bool:
        """Flush all cache"""
        try:
            self.client.flushall()
            return True
        except Exception as e:
            logger.error(f"Redis FLUSH error: {e}")
            return False
    
    def close(self):
        """Close Redis connection"""
        self.client.close()


# Global Redis instance
redis_client = RedisClient()
