from datetime import datetime

from pydantic import BaseModel, Field


class RagCreate(BaseModel):
    name: str
    description: str | None = None


class RagOut(BaseModel):
    id: str
    name: str
    description: str | None = None
    created_at: datetime


class RagInDB(BaseModel):
    name: str
    description: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
