import asyncio

from fastapi import APIRouter, BackgroundTasks

from .models import JobCreate, JobOut
from .service import create_item, list_items

router = APIRouter(prefix="/jobs", tags=["jobs"])


async def _simulate_work() -> None:
    await asyncio.sleep(1)


@router.get("/", response_model=list[JobOut])
def get_job_items():
    return list_items()


@router.post("/", response_model=JobOut)
def add_job_item(payload: JobCreate, background: BackgroundTasks):
    background.add_task(_simulate_work)
    return create_item(payload)
