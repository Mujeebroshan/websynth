from typing import Optional
from typing import Dict, Any
from src.clients.llm_client import LLMClient
from src.prompts.component_extraction_prompt import COMPONENT_EXTRACTION_PROMPT
from src.models.component_spec import ComponentSpec
from pydantic import ValidationError, BaseModel

class ComponentAnalyzer:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm = LLMClient(model=model, api_key=api_key)

    async def analyze(self, data: Dict[str, Any]) -> ComponentSpec:
        user_prompt = f"Analyze the following data: {str(data)}"
        result = await self.llm.generate_json(COMPONENT_EXTRACTION_PROMPT, user_prompt)
        
        if result and "components" in result and len(result["components"]) > 0:
            try:
                comp_data = result["components"][0]
                comp_data.setdefault("id", "root")
                comp_data.setdefault("type", comp_data.get("name", "div"))
                return ComponentSpec(**comp_data)
            except ValidationError:
                pass
        return ComponentSpec(id="root", type="div")
