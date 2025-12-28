"""MongoDB database connection for Training Service."""
import os
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from pymongo.errors import ConnectionFailure
import logging

logger = logging.getLogger(__name__)


class DatabaseConnection:
    """Manages MongoDB connection with async Motor driver."""

    client: AsyncIOMotorClient = None
    database: AsyncIOMotorDatabase = None

    @classmethod
    async def connect_to_database(cls) -> None:
        """Establish connection to MongoDB."""
        mongodb_url = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
        db_name = os.getenv("MONGODB_DB_NAME", "gowizard")

        try:
            cls.client = AsyncIOMotorClient(
                mongodb_url,
                maxPoolSize=10,
                minPoolSize=1,
                serverSelectionTimeoutMS=5000
            )

            # Verify connection
            await cls.client.admin.command('ping')
            cls.database = cls.client[db_name]

            logger.info(f"✅ Connected to MongoDB database: {db_name}")
        except ConnectionFailure as e:
            logger.error(f"❌ Failed to connect to MongoDB: {e}")
            raise

    @classmethod
    async def close_database_connection(cls) -> None:
        """Close MongoDB connection."""
        if cls.client:
            cls.client.close()
            logger.info("MongoDB connection closed")

    @classmethod
    def get_database(cls) -> AsyncIOMotorDatabase:
        """Get database instance."""
        if cls.database is None:
            raise RuntimeError("Database not initialized. Call connect_to_database() first.")
        return cls.database


# Dependency for FastAPI endpoints
async def get_database() -> AsyncIOMotorDatabase:
    """FastAPI dependency to get database instance."""
    return DatabaseConnection.get_database()
