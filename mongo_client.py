from pymongo import MongoClient
from django.conf import settings

_client = None
_db = None


def get_db():
    """
    Returns a singleton MongoDB database instance.
    Reuses the same MongoClient across all requests.
    """
    global _client, _db
    if _db is None:
        _client = MongoClient(settings.MONGO_URI)
        _db = _client[settings.MONGO_DB_NAME]
    return _db


def get_collection(name: str):
    """Shortcut to grab a specific collection."""
    return get_db()[name]
