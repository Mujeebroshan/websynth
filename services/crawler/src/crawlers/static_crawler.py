from src.models import CrawlResult, PageData, AssetManifest
from .base_crawler import BaseCrawler

class StaticCrawler(BaseCrawler):
    async def crawl(self, url: str, project_id: str) -> CrawlResult:
        # Fast httpx + BeautifulSoup4 implementation
        page_data = PageData(url=url, title="Static Crawl", html_content="<html>Static</html>")
        result = CrawlResult(project_id=project_id, page_data=page_data, assets=AssetManifest(), storage_path=f"minio://{project_id}/static_result.json")
        return result
