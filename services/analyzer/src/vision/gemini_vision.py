import litellm
import os

class GeminiVisionClient:
    def __init__(self):
        # Route through the local LiteLLM gateway, never direct to Gemini
        litellm.api_base = os.getenv("LITELLM_API_BASE", "http://llm-gateway:4000")
        
    async def analyze_image(self, image_data: str, prompt: str):
        """
        Send image data to the LiteLLM gateway for processing via gemini-3.5-flash.
        """
        response = await litellm.acompletion(
            model=os.getenv("VISION_MODEL", "vision-primary"),
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": image_data}}
                    ]
                }
            ]
        )
        return response.choices[0].message.content
