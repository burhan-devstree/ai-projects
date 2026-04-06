from fastapi import APIRouter

from .models import AgentCreate, AgentOut
from .service import create_item, list_items

router = APIRouter(prefix="/agent", tags=["agent"])


@router.get("/", response_model=list[AgentOut])
def get_agent_items():
    return list_items()


@router.post("/", response_model=AgentOut)
def add_agent_item(payload: AgentCreate):
    return create_item(payload)
