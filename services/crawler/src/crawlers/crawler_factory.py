import httpx
from typing import Optional
from .base_crawler import BaseCrawler
from .playwright_crawler import PlaywrightCrawler
from .crawl4ai_crawler import Crawl4AiCrawler
from .static_crawler import StaticCrawler
from .image_input_processor import ImageInputProcessor

def is_static_site(url: str) -> bool:
    try:
        response = httpx.get(url, timeout=5.0, headers={"User-Agent": "WebSynth/1.0"})
        if response.status_code != 200:
            return False
            
        html = response.text.lower()
        # If no scripts or typical SPA roots are found, it's likely a static site
        if "<script" not in html and 'id="root"' not in html and 'id="__next"' not in html:
            return True
        return False
    except Exception:
        return False

def needs_markdown(url: str) -> bool:
    # Heuristic for documentation or blog sites
    return "docs" in url or "blog" in url

def get_crawler(url: Optional[str] = None, is_image: bool = False) -> BaseCrawler:
    """Factory to return the appropriate crawler instance based on input."""
    if is_image:
        return ImageInputProcessor()
        
    if not url:
        raise ValueError("Must provide URL if not processing an image.")
        
    if needs_markdown(url):
        return Crawl4AiCrawler()
    
    if is_static_site(url):
        return StaticCrawler()
        
    # Default to Playwright for unknown sites (safest for modern web)
    return PlaywrightCrawler()
