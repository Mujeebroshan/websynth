import litellm
import os

class VisionTool:
    def __init__(self):
        litellm.api_base = os.getenv("LITELLM_API_BASE", "http://llm-gateway:4000")

    async def compare_images(self, base64_img1: str, base64_img2: str) -> str:
        prompt = "Compare these two screenshots. Detail any visual differences in layout, color, typography, or spacing."
        
        try:
            response = await litellm.acompletion(
                model=os.getenv("VISION_MODEL", "vision-primary"),
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_img1}"}},
                            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_img2}"}}
                        ]
                    }
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error in vision comparison: {str(e)}"
