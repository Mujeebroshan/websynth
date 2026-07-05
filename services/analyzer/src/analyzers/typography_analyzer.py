from typing import Optional
from typing import Dict, Any
from src.clients.llm_client import LLMClient
import json

class TypographyAnalyzer:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.llm = LLMClient(model=model, api_key=api_key)
        self.prompt = """
        You are a design system expert. Extract typography information from the provided CSS and metadata.
        Identify the main font families, base sizes, and headings styles.
        Return ONLY a JSON dictionary structured like:
        {
          "font_families": {"sans": "...", "serif": "...", "mono": "..."},
          "base_size": "16px",
          "headings": {"h1": {"size": "...", "weight": "..."}, "h2": {...}}
        }
        """

    async def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:
        css = data.get("page_data", {}).get("css_content", "")
        # Limit CSS
        user_prompt = f"Extract typography from this CSS: {css[:15000]}"
        result = await self.llm.generate_json(self.prompt, user_prompt)
        return result if result else {}
