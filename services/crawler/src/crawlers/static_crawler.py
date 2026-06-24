import httpx
from bs4 import BeautifulSoup
import html2text
from src.models import CrawlResult, PageData, AssetManifest
from .base_crawler import BaseCrawler

class StaticCrawler(BaseCrawler):
    async def crawl(self, url: str, project_id: str) -> CrawlResult:
        async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
            response = await client.get(url, headers={"User-Agent": "WebSynth/1.0"})
            response.raise_for_status()
            html_content = response.text

        soup = BeautifulSoup(html_content, 'html.parser')
        title = soup.title.string if soup.title else ""
        
        meta_tags = {}
        for meta in soup.find_all('meta'):
            name = meta.get('name', meta.get('property'))
            if name and meta.get('content'):
                meta_tags[name] = meta.get('content')
                
        # Extract inline CSS
        css_content = "\\n".join([style.get_text() for style in soup.find_all('style')])

        # Convert to markdown
        h2t = html2text.HTML2Text()
        h2t.ignore_links = False
        h2t.ignore_images = False
        markdown_content = h2t.handle(html_content)

        page_data = PageData(
            url=url, 
            title=title, 
            html_content=html_content,
            markdown_content=markdown_content,
            css_content=css_content,
            meta_tags=meta_tags
        )
        
        # Initialize an empty asset manifest (will be populated by extractors later)
        assets = AssetManifest()
        
        result = CrawlResult(
            project_id=project_id, 
            page_data=page_data, 
            assets=assets, 
            storage_path=f"minio://websynth-assets/{project_id}/crawl_result.json"
        )
        return result
