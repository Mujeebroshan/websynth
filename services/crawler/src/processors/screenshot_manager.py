import base64

class ScreenshotManager:
    async def capture_full_page(self, page) -> str:
        try:
            screenshot_bytes = await page.screenshot(full_page=True, type='jpeg', quality=80)
            return base64.b64encode(screenshot_bytes).decode('utf-8')
        except Exception:
            return ""
