from app.services.agents.base import BaseAgent
from app.services.agents.screening_agent import ScreeningAgent
from app.services.agents.scheduling_agent import SchedulingAgent
from app.services.agents.sourcing_agent import SourcingAgent
from app.services.agents.onboarding_agent import OnboardingAgent
from typing import Dict, Any, List

class RecruitingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="RecruitingAgent",
            system_prompt="""You are the Hiring Manager Orchestrator. 
            You coordinate Sourcing, Screening, Scheduling, and Onboarding.
            """
        )
        self.screener = ScreeningAgent()
        self.scheduler = SchedulingAgent()
        self.sourcer = SourcingAgent()
        self.onboarder = OnboardingAgent()

    async def process_new_role(self, job_description: str):
        # 1. Source
        candidates = await self.sourcer.source_candidates(job_description)
        
        results = []
        for candidate_resume in candidates:
            # 2. Screen
            screen_result = await self.screener.screen_candidate(candidate_resume, job_description)
            if screen_result["match_score"] > 80:
                # 3. Schedule if qualified
                # Mock candidate ID and time
                booked = await self.scheduler.book_slot(123, "2025-01-20", "10:00")
                results.append({"resume": candidate_resume, "status": "Interview Scheduled" if booked else "Scheduling Failed"})
            else:
                results.append({"resume": candidate_resume, "status": "Rejected"})
        
        return results

    async def hire_candidate(self, candidate_name: str, role: str):
        # 4. Onboard
        plan = await self.onboarder.create_onboarding_plan(candidate_name, role)
        return plan
