import os
import httpx

class LLMClient:
    def __init__(self):
        # Default to the internal LiteLLM gateway
        self.api_base = os.getenv("LITELLM_API_BASE", "http://llm-gateway:4000")
        self.model = os.getenv("CODEGEN_MODEL", "codegen-primary")
        
    async def generate_completion(self, system_prompt: str, user_prompt: str, temperature: float = 0.2) -> str:
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer sk-dummy" # LiteLLM needs a token, even dummy
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": temperature
        }
        
        async with httpx.AsyncClient(timeout=120.0) as client:
            try:
                response = await client.post(
                    f"{self.api_base}/v1/chat/completions",
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"]
            except httpx.HTTPStatusError as e:
                print(f"LLM Gateway Error: {e.response.status_code} - {e.response.text}")
                return "export default function FallbackComponent() { return <div>Generated Fallback</div>; }"
            except Exception as e:
                print(f"LLM Client Exception: {e}")
                return "export default function FallbackComponent() { return <div>Generated Fallback</div>; }"
