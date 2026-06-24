from .vision_router import VisionRouter

class ScreenshotAnalyzer:
    def __init__(self):
        self.router = VisionRouter()

    async def extract_layout_and_components(self, screenshot_base64: str) -> str:
        prompt = "Analyze this screenshot and identify the main layout sections and UI components."
        return await self.router.analyze(screenshot_base64, prompt)
