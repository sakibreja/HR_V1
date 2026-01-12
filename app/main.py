from fastapi import FastAPI
from app.core.config import settings
from app.api.api import api_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.on_event("startup")
async def startup_event():
    from app.db.session import engine
    from app.db.base import Base
    from app.models import Candidate, Job, Application # Ensure models are loaded
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
async def root():
    return {"message": "Welcome to the HR AI Agent Platform"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}
