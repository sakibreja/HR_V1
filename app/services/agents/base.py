import json
import logging
from typing import Any, Dict, List, Optional, Callable
from app.core.config import settings

logger = logging.getLogger(__name__)

class BaseAgent:
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.tools: Dict[str, Callable] = {}
        self.messages: List[Dict[str, str]] = [{"role": "system", "content": system_prompt}]

    def register_tool(self, name: str, func: Callable):
        """Registers a tool that the agent can call."""
        self.tools[name] = func

    async def aprocess(self, user_message: str, context: Optional[Dict] = None) -> str:
        """
        Main entry point for processing a user message.
        This is a simplified version. In a real implementation, you'd call the LLM here,
        handle tool calls (function calling), and loop until a final answer is derived.
        """
        self.messages.append({"role": "user", "content": user_message})
        
        response_content = await self.llm_call(self.messages)
        
        logger.info(f"Agent {self.name} processing: {user_message}")
        
        self.messages.append({"role": "assistant", "content": response_content})
        return response_content

    async def llm_call(self, messages: List[Dict[str, str]]) -> str:
        """
        Calls Groq API to get a response.
        """
        if not settings.GROQ_API_KEY:
            return f"[MOCK] (No API Key) Processed by {self.name}"

        try:
            from groq import AsyncGroq
            client = AsyncGroq(api_key=settings.GROQ_API_KEY)
            
            completion = await client.chat.completions.create(
                messages=messages,
                model="llama-3.3-70b-versatile",
            )
            return completion.choices[0].message.content
        except Exception as e:
            logger.error(f"Error calling Groq API: {e}")
            return f"Error processing request: {str(e)}"
