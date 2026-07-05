import os
import json
import asyncio
from typing import Dict, Any, Optional
import litellm

class LLMClient:
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        self.gateway_url = os.getenv("LLM_GATEWAY_URL", "http://llm-gateway:4000")
        self.default_model = os.getenv("DEFAULT_MODEL", "vision-primary")
        self.custom_model = model
        self.custom_api_key = api_key

    async def generate_json(self, system_prompt: str, user_prompt: str, retries: int = 3) -> Optional[Dict[str, Any]]:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        kwargs = {
            "messages": messages,
            "response_format": {"type": "json_object"},
            "temperature": 0.1,
        }
        
        if self.custom_api_key and self.custom_model:
            # Bypass proxy and use user credentials directly
            kwargs["model"] = self.custom_model
            kwargs["api_key"] = self.custom_api_key
            kwargs["api_base"] = "http://host.docker.internal:11434" if self.custom_model.startswith("ollama/") else None
        elif self.custom_model and self.custom_model.startswith("ollama/"):
            # Ollama doesn't require an API key
            kwargs["model"] = self.custom_model
            kwargs["api_key"] = "ollama"
            kwargs["api_base"] = "http://host.docker.internal:11434"
        else:
            # Use local gateway
            kwargs["model"] = self.default_model
            kwargs["api_base"] = self.gateway_url
            kwargs["custom_llm_provider"] = "openai" # proxy acts as openai endpoint
            kwargs["api_key"] = "sk-dummy" # litellm requires a dummy key for openai custom provider
            
        for attempt in range(retries):
            try:
                response = await litellm.acompletion(**kwargs)
                content = response.choices[0].message.content
                if content.startswith("```json"):
                    content = content[7:]
                if content.endswith("```"):
                    content = content[:-3]
                content = content.strip()
                return json.loads(content)
            except Exception as e:
                print(f"LLM Client attempt {attempt+1} failed: {e}")
            
            if attempt < retries - 1:
                await asyncio.sleep(2 ** attempt)
                
        return None
