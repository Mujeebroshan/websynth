from typing import Optional
from .base_crawler import BaseCrawler
from .playwright_crawler import PlaywrightCrawler
from .crawl4ai_crawler import Crawl4AiCrawler
from .static_crawler import StaticCrawler
from .image_input_processor import ImageInputProcessor

def js_detected(url: str) -> bool:
    # Dummy logic: real logic would do a quick fetch to see if body is mostly empty scripts
    return "spa" in url or "react" in url

def needs_markdown(url: str) -> bool:
    # Dummy logic: real logic would check if we need LLM-ready markdown (e.g. documentation sites)
    return "docs" in url

def get_crawler(url: Optional[str] = None, is_image: bool = False) -> BaseCrawler:
    """Factory to return the appropriate crawler instance based on input."""
    if is_image:
        return ImageInputProcessor()
        
    if not url:
        raise ValueError("Must provide URL if not processing an image.")
        
    if js_detected(url):
        return PlaywrightCrawler()
    elif needs_markdown(url):
        return Crawl4AiCrawler()
    else:
        return StaticCrawler()
