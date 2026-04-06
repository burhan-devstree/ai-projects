from datetime import datetime

from pydantic import BaseModel, Field


class JobCreate(BaseModel):
    name: str
    description: str | None = None


class JobOut(BaseModel):
    id: str
    name: str
    description: str | None = None
    status: str
    created_at: datetime


class JobInDB(BaseModel):
    name: str
    description: str | None = None
    status: str = "queued"
    created_at: datetime = Field(default_factory=datetime.utcnow)
