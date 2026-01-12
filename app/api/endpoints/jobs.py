from fastapi import APIRouter, HTTPException, Depends
from typing import List
from pydantic import BaseModel
from app.services.agents.jd_agent import JobDescriptionAgent

router = APIRouter()
jd_agent = JobDescriptionAgent()

class JobRequest(BaseModel):
    title: str
    department: str
    requirements: str

class JobResponse(BaseModel):
    title: str
    description: str

@router.post("/generate", response_model=JobResponse)
async def generate_job_description(item: JobRequest):
    """
    Uses the JobDescriptionAgent to generate a detailed JD using AI.
    """
    description = await jd_agent.generate_jd(item.title, item.requirements, item.department)
    return JobResponse(title=item.title, description=description)

@router.post("/")
async def create_job(item: JobRequest):
    # Logic to save to DB (omitted for brevity in this step)
    return {"status": "created", "title": item.title}
