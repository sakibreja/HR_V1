from app.services.agents.base import BaseAgent
from typing import Dict, Any
import json

class ScreeningAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ScreeningAgent",
            system_prompt="""You are an expert Talent Acquisition Specialist. 
            Your capability is to analyze resumes against job descriptions.
            You must output a JSON object with:
            - match_score (0-100)
            - key_skills_found (list)
            - missing_skills (list)
            - summary (short text analysis)
            """
        )

    async def screen_candidate(self, resume_text: str, job_requirements: str) -> Dict[str, Any]:
        prompt = f"Analyze this resume against these requirements.\n\nREQ:\n{job_requirements}\n\nRESUME:\n{resume_text}"
        response = await self.aprocess(prompt)
        
        # Mocking structured response for now as LLM isn't live
        # In prod, we'd use a Pydantic parser or JSON mode
        mock_response = {
            "match_score": 85,
            "key_skills_found": ["Python", "FastAPI"],
            "missing_skills": ["Kubernetes"],
            "summary": "Strong candidate but lacks K8s experience."
        }
        return mock_response
