from datetime import datetime

from pydantic import BaseModel, Field


class StreamCreate(BaseModel):
    name: str
    description: str | None = None


class StreamOut(BaseModel):
    id: str
    name: str
    description: str | None = None
    created_at: datetime


class StreamInDB(BaseModel):
    name: str
    description: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
