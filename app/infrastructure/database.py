"""
MongoDB setup using Motor (Asynchronous driver)
"""
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

# Global client and database instances
client: AsyncIOMotorClient = None
db = None

async def init_db():
    """Initialize MongoDB connection"""
    global client, db
    client = AsyncIOMotorClient(
        settings.MONGODB_URL,
        maxPoolSize=settings.DATABASE_POOL_SIZE,
        minPoolSize=5
    )
    db = client[settings.MONGODB_DB_NAME]
    
    # Create indexes if needed
    await db.users.create_index("email", unique=True)
    await db.users.create_index("usn", unique=True)

async def close_db():
    """Close MongoDB connection"""
    global client
    if client:
        client.close()

# Get database instance
def get_db():
    """Get database instance"""
    return db
