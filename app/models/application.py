from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.base import Base

class Application(Base):
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidate.id"))
    job_id = Column(Integer, ForeignKey("job.id"))
    
    status = Column(String, default="APPLIED") # APPLIED, SCREENED, INTERVIEWING, OFFER, REJECTED
    match_score = Column(Float, nullable=True) # Score from Screening Agent
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    candidate = relationship("Candidate", backref="applications")
    job = relationship("Job", backref="applications")
