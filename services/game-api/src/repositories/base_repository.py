"""Base repository pattern for database operations."""
from typing import Generic, TypeVar, Optional, List, Dict, Any
from motor.motor_asyncio import AsyncIOMotorCollection
from bson import ObjectId
from abc import ABC, abstractmethod

T = TypeVar('T')


class BaseRepository(ABC, Generic[T]):
    """Abstract base repository for CRUD operations."""

    def __init__(self, collection: AsyncIOMotorCollection):
        """
        Initialize repository with a MongoDB collection.

        Args:
            collection: Motor AsyncIOMotorCollection instance
        """
        self.collection = collection

    async def find_by_id(self, id: str) -> Optional[Dict[str, Any]]:
        """
        Find document by ID.

        Args:
            id: Document ID (string)

        Returns:
            Document dict or None if not found
        """
        if not ObjectId.is_valid(id):
            return None

        return await self.collection.find_one({"_id": ObjectId(id)})

    async def find_one(self, filter: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Find single document by filter.

        Args:
            filter: MongoDB query filter

        Returns:
            Document dict or None if not found
        """
        return await self.collection.find_one(filter)

    async def find_many(
        self,
        filter: Dict[str, Any],
        skip: int = 0,
        limit: int = 100,
        sort: Optional[List[tuple]] = None
    ) -> List[Dict[str, Any]]:
        """
        Find multiple documents with pagination.

        Args:
            filter: MongoDB query filter
            skip: Number of documents to skip
            limit: Maximum documents to return
            sort: Sort specification [(field, direction), ...]

        Returns:
            List of document dicts
        """
        cursor = self.collection.find(filter).skip(skip).limit(limit)

        if sort:
            cursor = cursor.sort(sort)

        return await cursor.to_list(length=limit)

    async def insert_one(self, document: Dict[str, Any]) -> str:
        """
        Insert single document.

        Args:
            document: Document to insert

        Returns:
            Inserted document ID as string
        """
        result = await self.collection.insert_one(document)
        return str(result.inserted_id)

    async def update_one(self, id: str, update: Dict[str, Any]) -> bool:
        """
        Update single document by ID.

        Args:
            id: Document ID
            update: Update operations (use $set, $push, etc.)

        Returns:
            True if document was modified, False otherwise
        """
        if not ObjectId.is_valid(id):
            return False

        result = await self.collection.update_one(
            {"_id": ObjectId(id)},
            update
        )

        return result.modified_count > 0

    async def update_many(self, filter: Dict[str, Any], update: Dict[str, Any]) -> int:
        """
        Update multiple documents.

        Args:
            filter: Query filter
            update: Update operations

        Returns:
            Number of documents modified
        """
        result = await self.collection.update_many(filter, update)
        return result.modified_count

    async def delete_one(self, id: str) -> bool:
        """
        Delete single document by ID.

        Args:
            id: Document ID

        Returns:
            True if document was deleted, False otherwise
        """
        if not ObjectId.is_valid(id):
            return False

        result = await self.collection.delete_one({"_id": ObjectId(id)})
        return result.deleted_count > 0

    async def delete_many(self, filter: Dict[str, Any]) -> int:
        """
        Delete multiple documents.

        Args:
            filter: Query filter

        Returns:
            Number of documents deleted
        """
        result = await self.collection.delete_many(filter)
        return result.deleted_count

    async def count(self, filter: Dict[str, Any] = None) -> int:
        """
        Count documents matching filter.

        Args:
            filter: Query filter (empty dict for all documents)

        Returns:
            Document count
        """
        if filter is None:
            filter = {}

        return await self.collection.count_documents(filter)

    async def exists(self, filter: Dict[str, Any]) -> bool:
        """
        Check if document exists matching filter.

        Args:
            filter: Query filter

        Returns:
            True if at least one document exists
        """
        count = await self.collection.count_documents(filter, limit=1)
        return count > 0
