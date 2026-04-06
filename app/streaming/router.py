import asyncio
from typing import AsyncGenerator

from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from .models import StreamCreate, StreamOut
from .service import create_item, list_items

router = APIRouter(prefix="/streaming", tags=["streaming"])


@router.get("/", response_model=list[StreamOut])
def get_stream_items():
    return list_items()


@router.post("/", response_model=StreamOut)
def add_stream_item(payload: StreamCreate):
    return create_item(payload)


@router.get("/ping-stream")
async def ping_stream():
    async def event_generator() -> AsyncGenerator[str, None]:
        for i in range(3):
            yield f"data: ping {i}\n\n"
            await asyncio.sleep(0.5)

    return StreamingResponse(event_generator(), media_type="text/event-stream")
