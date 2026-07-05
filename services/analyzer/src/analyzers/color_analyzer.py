from typing import Optional
from typing import Dict, Any
from src.clients.llm_client import LLMClient
import json

class ColorAnalyzer:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm = LLMClient(model=model, api_key=api_key)
        self.prompt = """
        You are a design system expert. Extract a primary, secondary, accent, background, and text color from the provided webpage data (CSS and metadata).
        Return ONLY a JSON dictionary where keys are color roles (e.g., 'primary', 'secondary', 'background', 'text') and values are hex color codes or CSS variables.
        Example: {"primary": "#ff0000", "background": "#ffffff", "text": "#000000"}
        """

    async def analyze(self, data: Dict[str, Any]) -> Dict[str, str]:
        css = data.get("page_data", {}).get("css_content", "")
        # Limit CSS to avoid token bloat
        user_prompt = f"Extract colors from this CSS: {css[:15000]}"
        result = await self.llm.generate_json(self.prompt, user_prompt)
        return result if result else {}
