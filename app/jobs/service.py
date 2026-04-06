from typing import List

from bson import ObjectId

from app.core.database import get_collection

from .models import JobCreate, JobInDB, JobOut


def _to_out(doc: dict) -> JobOut:
    return JobOut(
        id=str(doc["_id"]),
        name=doc["name"],
        description=doc.get("description"),
        status=doc["status"],
        created_at=doc["created_at"],
    )


def list_items() -> List[JobOut]:
    coll = get_collection("job_items")
    docs = list(coll.find().sort("created_at", -1))
    return [_to_out(d) for d in docs]


def create_item(payload: JobCreate) -> JobOut:
    coll = get_collection("job_items")
    doc = JobInDB(**payload.model_dump()).model_dump()
    result = coll.insert_one(doc)
    saved = coll.find_one({"_id": ObjectId(result.inserted_id)})
    return _to_out(saved)
