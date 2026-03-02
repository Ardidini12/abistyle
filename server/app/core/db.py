from pymongo import AsyncMongoClient
from pymongo.server_api import ServerApi
from app.core.config import settings

# Global client variable
client: AsyncMongoClient = None


async def connect_db():
    """Connect to MongoDB on startup"""
    global client

    uri = settings.MONGO_URI
    client = AsyncMongoClient(uri, server_api=ServerApi("1"))

    # Ping to confirm connection
    try:
        await client.admin.command("ping")
        print("Pinged your deployment. You successfully connected to MongoDB!")
    except Exception as e:
        print(f"Connection failed: {e}")
        raise


async def close_db():
    """Close MongoDB connection on shutdown"""
    global client

    if client:
        await client.close()  # Use await here
        print("Closed MongoDB connection, goodbye!")


async def get_database():
    """Get database instance for dependency injection"""
    if client is None:
        raise RuntimeError("Database not connected")
    return client[settings.MONGO_DB]
