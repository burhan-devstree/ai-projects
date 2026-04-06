from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.agent.router import router as agent_router
from app.core.config import settings
from app.core.database import close_db, init_db
from app.core.logger import init_logging
from app.extractor.router import router as extractor_router
from app.jobs.router import router as jobs_router
from app.rag.router import router as rag_router
from app.streaming.router import router as streaming_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_logging()
    init_db()
    yield
    close_db()


app = FastAPI(
    title=settings.app_name,
    description="Backend AI platform with modular services.",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(rag_router)
app.include_router(agent_router)
app.include_router(extractor_router)
app.include_router(streaming_router)
app.include_router(jobs_router)


@app.get("/")
async def root():
    return {
        "name": settings.app_name,
        "env": settings.app_env,
        "docs": "/docs",
    }
