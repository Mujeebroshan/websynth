import os
import json
import httpx
import asyncio
from typing import Dict, Any, Optional

class LLMClient:
    def __init__(self):
        self.gateway_url = os.getenv("LLM_GATEWAY_URL", "http://llm-gateway:4000/v1/chat/completions")
        self.default_model = os.getenv("DEFAULT_MODEL", "gemini-1.5-pro")

    async def generate_json(self, system_prompt: str, user_prompt: str, retries: int = 3) -> Optional[Dict[str, Any]]:
        headers = {"Content-Type": "application/json"}
        payload = {
            "model": self.default_model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "response_format": {"type": "json_object"}
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            for attempt in range(retries):
                try:
                    response = await client.post(self.gateway_url, json=payload, headers=headers)
                    if response.status_code == 200:
                        data = response.json()
                        content = data['choices'][0]['message']['content']
                        # Try to parse the content as JSON
                        return json.loads(content)
                    else:
                        print(f"LLM Gateway error: {response.status_code} - {response.text}")
                except Exception as e:
                    print(f"LLM Client attempt {attempt+1} failed: {e}")
                
                if attempt < retries - 1:
                    await asyncio.sleep(2 ** attempt)
                    
        return None
