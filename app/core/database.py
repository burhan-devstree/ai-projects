from typing import Optional

from pymongo import MongoClient
from pymongo.database import Database

from .config import settings

_client: Optional[MongoClient] = None
_db: Optional[Database] = None


def get_db() -> Database:
    if _db is None:
        raise RuntimeError("Database not initialized")
    return _db


def init_db() -> None:
    global _client, _db
    _client = MongoClient(settings.mongodb_uri)
    _db = _client[settings.mongodb_db]


def close_db() -> None:
    if _client is not None:
        _client.close()


def get_collection(name: str):
    return get_db()[name]
