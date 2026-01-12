from app.services.agents.base import BaseAgent
from typing import List

class SourcingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SourcingAgent",
            system_prompt="You are a Sourcing Specialist. Find candidates from various platforms."
        )

    async def source_candidates(self, job_requirements: str) -> List[str]:
        # Mock finding candidates
        return ["Candidate_A_Resume_Text", "Candidate_B_Resume_Text"]
