from fastapi import APIRouter

from .models import RagCreate, RagOut
from .service import create_item, list_items

router = APIRouter(prefix="/rag", tags=["rag"])


@router.get("/", response_model=list[RagOut])
def get_rag_items():
    return list_items()


@router.post("/", response_model=RagOut)
def add_rag_item(payload: RagCreate):
    return create_item(payload)
