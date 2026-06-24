from .gemini_vision import GeminiVisionClient

class VisionRouter:
    def __init__(self):
        self.primary_client = GeminiVisionClient()
        # Fallback clients can be added here (e.g., groq_vision)

    async def analyze(self, image_data: str, prompt: str):
        # The Litellm gateway handles the fallback logic primarily,
        # but if the gateway itself fails, we could implement circuit breaking here.
        return await self.primary_client.analyze_image(image_data, prompt)
