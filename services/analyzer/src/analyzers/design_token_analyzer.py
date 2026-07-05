from typing import Optional
from typing import Dict, Any
from src.clients.llm_client import LLMClient
from src.prompts.design_token_prompt import DESIGN_TOKEN_PROMPT
from src.models.design_tokens import DesignTokens
from pydantic import ValidationError

class DesignTokenAnalyzer:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm = LLMClient(model=model, api_key=api_key)

    async def analyze(self, data: Dict[str, Any]) -> DesignTokens:
        user_prompt = f"Analyze the following data: {str(data)}"
        result = await self.llm.generate_json(DESIGN_TOKEN_PROMPT, user_prompt)
        
        if result:
            try:
                return DesignTokens(**result)
            except ValidationError:
                pass
        return DesignTokens()
