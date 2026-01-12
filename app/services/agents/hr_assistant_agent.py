from app.services.agents.base import BaseAgent
from typing import Dict, Any

class HRAssistantAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="HRAssistantAgent",
            system_prompt="""You are an AI HR Assistant for company employees. 
            Answer questions about policies, benefits, and holidays.
            """
        )
        # Mock knowledge base
        self.knowledge = {
            "remote work": "Employees can work remotely up to 3 days a week.",
            "vacation": "20 days of paid time off per year.",
            "probation": "Standard probation period is 3 months."
        }

    async def answer_query(self, user_query: str) -> str:
        # Simple keyword matching for demo, or fallback to LLM
        query_lower = user_query.lower()
        context = ""
        for key, value in self.knowledge.items():
            if key in query_lower:
                context += f"{key}: {value}\n"
        
        if context:
            prompt = f"Answer the user query based on this policy:\n{context}\n\nQuery: {user_query}"
            return await self.aprocess(prompt)
        else:
             return await self.aprocess(f"Answer politely that you don't know about: {user_query}")
