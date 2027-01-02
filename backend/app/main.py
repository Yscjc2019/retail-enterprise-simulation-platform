from fastapi import FastAPI

from app.api.health import router as health_router

app = FastAPI(
    title="Retail Enterprise Simulation Platform",
    description="A modular retail and finance enterprise simulation platform.",
    version="0.1.0",
)

app.include_router(health_router)
