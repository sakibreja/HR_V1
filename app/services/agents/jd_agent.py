from app.services.agents.base import BaseAgent
from typing import Dict, Any

class JobDescriptionAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="JobDescriptionAgent",
            system_prompt="""You are an expert HR Specialist AI. Your goal is to create professional, compliant, and inclusive Job Descriptions. 
            You should include sections for Responsibilities, Requirements, Benefits, and Company Culture.
            Ensure the tone is professional yet engaging."""
        )

    async def generate_jd(self, title: str, requirements: str, department: str) -> str:
        prompt = f"Create a Job Description for the role of '{title}' in the '{department}' department.\nKey Requirements:\n{requirements}"
        response = await self.aprocess(prompt)
        # In a real scenario, we might parse the response to JSON or a specific format
        return response
