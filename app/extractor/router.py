from fastapi import APIRouter

from .models import ExtractorCreate, ExtractorOut
from .service import create_item, list_items

router = APIRouter(prefix="/extractor", tags=["extractor"])


@router.get("/", response_model=list[ExtractorOut])
def get_extractor_items():
    return list_items()


@router.post("/", response_model=ExtractorOut)
def add_extractor_item(payload: ExtractorCreate):
    return create_item(payload)
