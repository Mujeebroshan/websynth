from typing import Optional
from typing import Dict, Any, List
from src.clients.llm_client import LLMClient
import json

class InteractionAnalyzer:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm = LLMClient(model=model, api_key=api_key)
        self.prompt = """
        You are a UX/UI expert. Analyze the provided HTML, CSS, and list of JS libraries to identify the main interactive elements (e.g., modals, carousels, dropdowns, accordions).
        Return ONLY a JSON list of dictionaries, where each dictionary represents an interaction type.
        Example: [{"type": "modal", "selector": ".dialog", "description": "Triggered on click"}]
        """

    async def analyze(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        html = data.get("page_data", {}).get("html_content", "")
        js_libs = data.get("assets", {}).get("js_files", [])
        # Limit HTML to avoid token bloat
        user_prompt = f"Libraries: {js_libs}\\nHTML snippet: {html[:15000]}"
        result = await self.llm.generate_json(self.prompt, user_prompt)
        return result if isinstance(result, list) else []
