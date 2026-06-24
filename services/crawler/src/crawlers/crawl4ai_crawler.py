from src.models import CrawlResult, PageData, AssetManifest
from .base_crawler import BaseCrawler
from crawl4ai import AsyncWebCrawler

class Crawl4AiCrawler(BaseCrawler):
    async def crawl(self, url: str, project_id: str) -> CrawlResult:
        async with AsyncWebCrawler(verbose=True) as crawler:
            result = await crawler.arun(url=url)
            
            markdown = result.markdown if hasattr(result, "markdown") else ""
            if not markdown and hasattr(result, "extracted_content"):
                markdown = result.extracted_content
                
            page_data = PageData(
                url=url,
                title=result.title if hasattr(result, "title") else "Crawl4AI Page",
                html_content=result.html if hasattr(result, "html") else "",
                markdown_content=markdown
            )
            
            storage_path = f"minio://{project_id}/crawl4ai_result.json"
            return CrawlResult(
                project_id=project_id,
                page_data=page_data,
                assets=AssetManifest(),
                storage_path=storage_path
            )
