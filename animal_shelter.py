"""
AnimalShelter: MongoDB CRUD interface for the aac database, animals collection.
"""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """
    Handles CRUD operations for the animals collection in the aac database.
    """

    def __init__(self, username: str, password: str) -> None:
        """
        Connect to MongoDB and set the aac database and animals collection.

        Args:
            username: MongoDB username for authentication.
            password: MongoDB password for authentication.
        """
        self.client = None
        self.database = None
        try:
            # Connect to MongoDB on localhost:27017 with credentials
            self.client = MongoClient(
                f"mongodb://{username}:{password}@localhost:27017/"
            )
            self.database = self.client["aac"]
            # Verify connection (optional; raises if auth fails)
            self.client.server_info()
        except PyMongoError as e:
            raise ConnectionError(f"Failed to connect to MongoDB: {e}") from e

    def create(self, data: dict) -> bool:
        """
        Insert a single document into the animals collection.

        Args:
            data: Dictionary representing the document to insert.

        Returns:
            True if insert succeeded, False otherwise.
        """
        if not isinstance(data, dict):
            return False
        try:
            self.database.animals.insert_one(data)
            return True
        except PyMongoError:
            return False

    def read(self, query: dict) -> list:
        """
        Search the animals collection with the given query.

        Args:
            query: MongoDB query filter (e.g. {} for all documents).

        Returns:
            List of matching documents.
        """
        try:
            cursor = self.database.animals.find(query)
            return list(cursor)
        except PyMongoError:
            return []

    def update(self, query: dict, update_data: dict) -> int:
        """
        Update all documents matching the query using update_many.

        Args:
            query: MongoDB query filter.
            update_data: Update specification (e.g. {"$set": {...}}).

        Returns:
            Number of modified documents.
        """
        try:
            result = self.database.animals.update_many(query, update_data)
            return result.modified_count
        except PyMongoError:
            return 0

    def delete(self, query: dict) -> int:
        """
        Delete all documents matching the query using delete_many.

        Args:
            query: MongoDB query filter.

        Returns:
            Number of deleted documents.
        """
        try:
            result = self.database.animals.delete_many(query)
            return result.deleted_count
        except PyMongoError:
            return 0
