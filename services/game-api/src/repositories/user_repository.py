"""User repository for user-specific database operations."""
from typing import Optional, Dict, Any
from motor.motor_asyncio import AsyncIOMotorDatabase

from .base_repository import BaseRepository


class UserRepository(BaseRepository):
    """Repository for User collection operations."""

    def __init__(self, db: AsyncIOMotorDatabase):
        """
        Initialize UserRepository.

        Args:
            db: MongoDB database instance
        """
        super().__init__(db.users)

    async def find_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Find user by email address.

        Args:
            email: User email

        Returns:
            User document or None
        """
        return await self.find_one({"email": email})

    async def find_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Find user by username.

        Args:
            username: Username

        Returns:
            User document or None
        """
        return await self.find_one({"username": username})

    async def email_exists(self, email: str) -> bool:
        """
        Check if email already exists.

        Args:
            email: Email to check

        Returns:
            True if email exists
        """
        return await self.exists({"email": email})

    async def username_exists(self, username: str) -> bool:
        """
        Check if username already exists.

        Args:
            username: Username to check

        Returns:
            True if username exists
        """
        return await self.exists({"username": username})

    async def update_last_login(self, user_id: str) -> bool:
        """
        Update user's last login timestamp.

        Args:
            user_id: User ID

        Returns:
            True if updated successfully
        """
        from datetime import datetime

        return await self.update_one(
            user_id,
            {"$set": {"last_login": datetime.utcnow()}}
        )

    async def update_preferences(self, user_id: str, preferences: Dict[str, Any]) -> bool:
        """
        Update user preferences.

        Args:
            user_id: User ID
            preferences: Preferences dictionary

        Returns:
            True if updated successfully
        """
        return await self.update_one(
            user_id,
            {"$set": {"preferences": preferences}}
        )

    async def deactivate_user(self, user_id: str) -> bool:
        """
        Deactivate user account.

        Args:
            user_id: User ID

        Returns:
            True if deactivated successfully
        """
        return await self.update_one(
            user_id,
            {"$set": {"is_active": False}}
        )

    async def activate_user(self, user_id: str) -> bool:
        """
        Activate user account.

        Args:
            user_id: User ID

        Returns:
            True if activated successfully
        """
        return await self.update_one(
            user_id,
            {"$set": {"is_active": True}}
        )
