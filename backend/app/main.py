from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import close_mongo_connection, connect_to_mongo
from app.routes.analytics import router as analytics_router
from app.routes.complaints import router as complaints_router
from app.routes.input import router as input_router
from app.routes.officers import router as officers_router
from app.routes.whatsapp import router as whatsapp_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    await connect_to_mongo()
    yield
    await close_mongo_connection()


app = FastAPI(
    title="Civix-Pulse Backend",
    description="Agentic Governance & Grievance Resolution Swarm API",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(input_router, prefix="/api/input", tags=["Input"])
app.include_router(whatsapp_router, prefix="/api/whatsapp", tags=["WhatsApp"])
app.include_router(complaints_router, prefix="/api/complaints", tags=["Complaints"])
app.include_router(officers_router, prefix="/api/officers", tags=["Officers"])
app.include_router(analytics_router, prefix="/api/analytics", tags=["Analytics"])


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
