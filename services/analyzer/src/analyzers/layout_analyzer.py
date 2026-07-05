from typing import Optional
from typing import Dict, Any, List
from src.clients.llm_client import LLMClient
from src.prompts.layout_analysis_prompt import LAYOUT_ANALYSIS_PROMPT

class LayoutAnalyzer:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm = LLMClient(model=model, api_key=api_key)

    async def analyze(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        user_prompt = f"Analyze the following data: {str(data)}"
        result = await self.llm.generate_json(LAYOUT_ANALYSIS_PROMPT, user_prompt)
        
        if result and "regions" in result:
            return result["regions"]
        return []
