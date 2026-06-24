from abc import ABC, abstractmethod
from typing import Optional
from src.models import CrawlResult

class BaseCrawler(ABC):
    @abstractmethod
    async def crawl(self, url: str, project_id: str) -> CrawlResult:
        """Crawl the given URL and return the structured result."""
        pass

    async def process_image(self, image_base64: str, project_id: str) -> CrawlResult:
        """Process an image directly (if applicable to the crawler)."""
        raise NotImplementedError("This crawler does not support direct image processing.")
