from app.services.agents.base import BaseAgent
from typing import Dict, Any

class OnboardingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="OnboardingAgent",
            system_prompt="You are an Onboarding Specialist. Create onboarding plans for new hires."
        )

    async def create_onboarding_plan(self, candidate_name: str, role: str) -> str:
        return f"Onboarding Plan for {candidate_name} ({role}):\n1. Welcome Email\n2. IT Setup\n3. Team Intro"
