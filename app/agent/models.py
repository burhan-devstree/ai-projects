from datetime import datetime

from pydantic import BaseModel, Field


class AgentCreate(BaseModel):
    name: str
    description: str | None = None


class AgentOut(BaseModel):
    id: str
    name: str
    description: str | None = None
    created_at: datetime


class AgentInDB(BaseModel):
    name: str
    description: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
