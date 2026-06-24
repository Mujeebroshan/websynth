from src.models import CrawlResult, PageData, AssetManifest
from .base_crawler import BaseCrawler

class ImageInputProcessor(BaseCrawler):
    async def crawl(self, url: str, project_id: str) -> CrawlResult:
        raise NotImplementedError("ImageInputProcessor does not support URL crawling.")
        
    async def process_image(self, image_base64: str, project_id: str) -> CrawlResult:
        # Process the image, maybe use VLM to extract layout, etc.
        page_data = PageData(url="image_input", title="Image Upload")
        result = CrawlResult(project_id=project_id, page_data=page_data, assets=AssetManifest(), storage_path=f"minio://{project_id}/image_result.json")
        return result
