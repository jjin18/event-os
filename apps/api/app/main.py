from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.ops_graph import ops_app
from app.config import get_settings
from app.db.session import engine, get_db

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(title="Event OS API", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/health/db")
async def health_db(db: AsyncSession = Depends(get_db)):
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "db": "connected"}


class BriefRequest(BaseModel):
    brief: str = Field(..., min_length=1)


@app.post("/agents/ops/plan")
async def ops_plan(body: BriefRequest):
    """Ops Agent: brief → plan (stub graph)."""
    out = await ops_app.ainvoke({"brief": body.brief})
    return {"plan_summary": out.get("plan_summary", "")}
