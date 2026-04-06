from pymongo.database import Database

from .database import get_db


def get_database() -> Database:
    return get_db()


def get_current_user() -> dict:
    # Placeholder for auth; replace with real implementation
    return {"id": "demo", "role": "admin"}
