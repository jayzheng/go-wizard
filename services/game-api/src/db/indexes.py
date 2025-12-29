"""MongoDB index creation for all collections."""
from motor.motor_asyncio import AsyncIOMotorDatabase
import logging

logger = logging.getLogger(__name__)


async def create_users_indexes(db: AsyncIOMotorDatabase) -> None:
    """Create indexes for users collection."""
    users = db.users

    # Email index (unique)
    await users.create_index("email", unique=True, name="email_unique_idx")
    logger.info("✅ Created unique index on users.email")

    # Username index (unique)
    await users.create_index("username", unique=True, name="username_unique_idx")
    logger.info("✅ Created unique index on users.username")

    # Created_at index for recent users query (descending)
    await users.create_index([("created_at", -1)], name="created_at_desc_idx")
    logger.info("✅ Created index on users.created_at")


async def create_games_indexes(db: AsyncIOMotorDatabase) -> None:
    """Create indexes for games collection."""
    games = db.games

    # Compound index: user_id + created_at (for user's games sorted by date)
    await games.create_index(
        [("user_id", 1), ("created_at", -1)],
        name="user_games_idx"
    )
    logger.info("✅ Created compound index on games.user_id + created_at")

    # Game status index (for filtering in-progress games)
    await games.create_index("game_status", name="game_status_idx")
    logger.info("✅ Created index on games.game_status")

    # Tags index (for searching by tag)
    await games.create_index("tags", name="tags_idx")
    logger.info("✅ Created index on games.tags")

    # Public games index (for public games feed)
    await games.create_index(
        [("is_public", 1), ("created_at", -1)],
        name="public_games_idx"
    )
    logger.info("✅ Created index on games.is_public + created_at")


async def create_sgf_indexes(db: AsyncIOMotorDatabase) -> None:
    """Create indexes for sgf_files collection."""
    sgf_files = db.sgf_files

    # User's SGF files sorted by upload date
    await sgf_files.create_index(
        [("user_id", 1), ("uploaded_at", -1)],
        name="user_sgf_idx"
    )
    logger.info("✅ Created compound index on sgf_files.user_id + uploaded_at")

    # Search by player names
    await sgf_files.create_index("metadata.player_black", name="player_black_idx")
    await sgf_files.create_index("metadata.player_white", name="player_white_idx")
    logger.info("✅ Created indexes on sgf_files player names")

    # Search by event/tournament
    await sgf_files.create_index("metadata.event", name="event_idx")
    logger.info("✅ Created index on sgf_files.metadata.event")


async def create_training_indexes(db: AsyncIOMotorDatabase) -> None:
    """Create indexes for training_sessions and training_snapshots collections."""
    training_sessions = db.training_sessions
    training_snapshots = db.training_snapshots

    # Training sessions
    await training_sessions.create_index(
        [("user_id", 1), ("started_at", -1)],
        name="user_sessions_idx"
    )
    await training_sessions.create_index("status", name="session_status_idx")
    await training_sessions.create_index("session_name", unique=True, name="session_name_unique_idx")
    logger.info("✅ Created indexes on training_sessions")

    # Training snapshots
    await training_snapshots.create_index(
        [("training_session_id", 1), ("games_played", 1)],
        name="session_snapshots_idx"
    )
    await training_snapshots.create_index([("created_at", -1)], name="snapshot_created_idx")
    await training_snapshots.create_index("is_playable", name="playable_snapshots_idx")
    logger.info("✅ Created indexes on training_snapshots")


async def create_all_indexes(db: AsyncIOMotorDatabase) -> None:
    """Create all database indexes."""
    logger.info("🔧 Creating database indexes...")

    await create_users_indexes(db)
    await create_games_indexes(db)
    await create_sgf_indexes(db)
    await create_training_indexes(db)

    logger.info("✅ All database indexes created successfully")
