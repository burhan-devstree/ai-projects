from datetime import datetime

from pydantic import BaseModel, Field


class ExtractorCreate(BaseModel):
    name: str
    description: str | None = None


class ExtractorOut(BaseModel):
    id: str
    name: str
    description: str | None = None
    created_at: datetime


class ExtractorInDB(BaseModel):
    name: str
    description: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
