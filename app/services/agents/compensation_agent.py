from app.services.agents.base import BaseAgent
from typing import Dict, Any

class CompensationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CompensationAgent",
            system_prompt="""You are a Compensation & Benefits Expert.
            Determine fair market value salary ranges based on role, location, and experience.
            """
        )

    async def determine_salary_band(self, role: str, location: str, experience_years: int) -> Dict[str, int]:
        # Simple deterministic logic for demo
        base_salary = 50000
        if "Senior" in role:
            base_salary += 40000
        if "Lead" in role:
            base_salary += 70000
        if location in ["SF", "NY", "Remote"]:
            base_salary *= 1.2
            
        return {
            "min": int(base_salary * 0.9),
            "max": int(base_salary * 1.1),
            "currency": "USD"
        }
