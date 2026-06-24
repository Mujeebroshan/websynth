from urllib.parse import urlparse
from playwright.async_api import async_playwright
import html2text
from src.models import CrawlResult, PageData, AssetManifest
from .base_crawler import BaseCrawler
from src.anti_detection.user_agent_rotator import UserAgentRotator
from src.anti_detection.crawl_rate_limiter import CrawlRateLimiter

class PlaywrightCrawler(BaseCrawler):
    def __init__(self):
        self.ua_rotator = UserAgentRotator()
        self.rate_limiter = CrawlRateLimiter()

    async def crawl(self, url: str, project_id: str) -> CrawlResult:
        domain = urlparse(url).netloc
        await self.rate_limiter.wait(domain)
        
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent=self.ua_rotator.get_random(),
                viewport={'width': 1920, 'height': 1080}
            )
            page = await context.new_page()
            
            # Apply stealth removed due to import error
            
            await page.goto(url, wait_until='networkidle', timeout=60000)
            
            html_content = await page.content()
            title = await page.title()
            
            # Extract meta tags
            meta_tags_handle = await page.query_selector_all('meta')
            meta_tags = {}
            for meta in meta_tags_handle:
                name = await meta.get_attribute('name') or await meta.get_attribute('property')
                content = await meta.get_attribute('content')
                if name and content:
                    meta_tags[name] = content

            # Extract inline CSS
            style_tags = await page.query_selector_all('style')
            css_parts = []
            for style in style_tags:
                text = await style.inner_text()
                if text:
                    css_parts.append(text)
            css_content = "\\n".join(css_parts)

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
            
            await browser.close()
            
            result = CrawlResult(
                project_id=project_id, 
                page_data=page_data, 
                assets=assets, 
                storage_path=f"minio://websynth-assets/{project_id}/crawl_result.json"
            )
            return result
