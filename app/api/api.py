from fastapi import APIRouter
from app.api.endpoints import jobs, candidates, workflow

api_router = APIRouter()
api_router.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
api_router.include_router(candidates.router, prefix="/candidates", tags=["candidates"])
api_router.include_router(workflow.router, prefix="/workflow", tags=["workflow"])
