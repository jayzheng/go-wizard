"""Database initialization script - creates collections and indexes."""
import asyncio
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from motor.motor_asyncio import AsyncIOMotorClient
from src.db.indexes import create_all_indexes
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def initialize_database():
    """Initialize MongoDB database with collections and indexes."""
    # Get MongoDB connection details from environment
    mongodb_url = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
    db_name = os.getenv("MONGODB_DB_NAME", "gowizard")

    logger.info(f"🔌 Connecting to MongoDB: {mongodb_url}")

    # Connect to MongoDB
    client = AsyncIOMotorClient(mongodb_url)
    db = client[db_name]

    try:
        # Verify connection
        await client.admin.command('ping')
        logger.info(f"✅ Connected to database: {db_name}")

        # Create collections (MongoDB creates them automatically on first insert)
        # But we can explicitly create them for clarity
        collections = ["users", "games", "sgf_files", "training_sessions", "training_snapshots"]

        existing_collections = await db.list_collection_names()

        for collection in collections:
            if collection not in existing_collections:
                await db.create_collection(collection)
                logger.info(f"📦 Created collection: {collection}")
            else:
                logger.info(f"📦 Collection already exists: {collection}")

        # Create indexes
        await create_all_indexes(db)

        logger.info("✅ Database initialization complete!")

    except Exception as e:
        logger.error(f"❌ Database initialization failed: {e}")
        raise
    finally:
        client.close()
        logger.info("🔌 Database connection closed")


if __name__ == "__main__":
    # Load environment variables
    from dotenv import load_dotenv
    load_dotenv()

    # Run initialization
    asyncio.run(initialize_database())
