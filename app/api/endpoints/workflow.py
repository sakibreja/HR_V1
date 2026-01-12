from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Any
from app.services.agents.recruiting_agent import RecruitingAgent

router = APIRouter()
recruiting_agent = RecruitingAgent()

class ApplicationRequest(BaseModel):
    candidate_id: int
    job_id: int
    job_description: str # Passed for simplicity, or fetched via ID
    resume_text: str # Passed for simplicity

class WorkflowResult(BaseModel):
    match_score: float
    status: str
    interview_scheduled: bool

@router.post("/process_application", response_model=WorkflowResult)
async def process_application(request: ApplicationRequest):
    """
    Triggers the Recruiting Agent to screen and potentially schedule the candidate.
    """
    # 1. Screen
    screen_result = await recruiting_agent.screener.screen_candidate(request.resume_text, request.job_description)
    match_score = screen_result.get("match_score", 0)
    
    status = "REJECTED"
    interview_scheduled = False
    
    if match_score >= 80:
        status = "INTERVIEW_PROCESS"
        # 2. Schedule
        interview_scheduled = await recruiting_agent.scheduler.book_slot(request.candidate_id, "2025-02-01", "10:00")
        if interview_scheduled:
            status = "INTERVIEW_SCHEDULED"
    
    return WorkflowResult(
        match_score=match_score,
        status=status,
        interview_scheduled=interview_scheduled
    )
