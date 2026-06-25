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

            import base64
            # Capture full page screenshot
            screenshot_bytes = await page.screenshot(full_page=True)
            screenshot_b64 = base64.b64encode(screenshot_bytes).decode('utf-8')

            # Extract media assets
            media_assets = await page.evaluate('''() => {
                const getSrcs = (selector) => Array.from(document.querySelectorAll(selector)).map(el => el.src || el.currentSrc || el.getAttribute('srcset') || '').filter(Boolean);
                const getLinks = (selector, attr) => Array.from(document.querySelectorAll(selector)).map(el => el.getAttribute(attr) || el[attr]).filter(Boolean);
                return {
                    images: getSrcs('img, picture source'),
                    videos: getSrcs('video, video source'),
                    posters: Array.from(document.querySelectorAll('video[poster]')).map(v => v.getAttribute('poster')).filter(Boolean),
                    embeds: Array.from(document.querySelectorAll('iframe')).map(i => i.src).filter(Boolean),
                    css: getLinks('link[rel="stylesheet"]', 'href'),
                    js: getLinks('script[src]', 'src')
                };
            }''')

            page_data = PageData(
                url=url, 
                title=title, 
                html_content=html_content,
                markdown_content=markdown_content,
                css_content=css_content,
                meta_tags=meta_tags
            )
            
            assets = AssetManifest(
                images=list(set(media_assets['images'])),
                videos=list(set(media_assets['videos'])),
                video_posters=list(set(media_assets['posters'])),
                embeds=list(set(media_assets['embeds'])),
                css_files=list(set(media_assets['css'])),
                js_files=list(set(media_assets['js']))
            )
            
            await browser.close()
            
            from src.processors.css_variable_extractor import CssVariableExtractor
            from src.processors.js_library_detector import JsLibraryDetector
            from src.processors.breakpoint_extractor import BreakpointExtractor
            
            css_vars = CssVariableExtractor().extract(css_content)
            detected_libs = JsLibraryDetector().extract(list(set(media_assets['js']))) if hasattr(JsLibraryDetector, 'extract') else JsLibraryDetector().detect(list(set(media_assets['js'])))
            breakpoints = BreakpointExtractor().extract(css_content)

            result = CrawlResult(
                project_id=project_id, 
                page_data=page_data, 
                assets=assets,
                screenshot_base64=screenshot_b64,
                css_variables=css_vars,
                detected_libraries=detected_libs,
                breakpoints=breakpoints,
                storage_path=f"minio://websynth-assets/{project_id}/crawl_result.json"
            )
            return result
