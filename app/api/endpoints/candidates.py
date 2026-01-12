from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class CandidateCreate(BaseModel):
    full_name: str
    email: str
    resume_text: str

class CandidateResponse(BaseModel):
    id: int
    full_name: str
    status: str = "created"

@router.post("/", response_model=CandidateResponse)
async def create_candidate(candidate: CandidateCreate):
    # Mock database save
    return CandidateResponse(id=1, full_name=candidate.full_name)

@router.get("/{candidate_id}", response_model=CandidateResponse)
async def get_candidate(candidate_id: int):
    return CandidateResponse(id=candidate_id, full_name="John Doe")
