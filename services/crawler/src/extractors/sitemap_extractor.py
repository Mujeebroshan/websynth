import httpx
from urllib.parse import urlparse

class SitemapExtractor:
    async def extract(self, url: str) -> list:
        urls = []
        parsed = urlparse(url)
        sitemap_url = f"{parsed.scheme}://{parsed.netloc}/sitemap.xml"
        
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(sitemap_url)
                if response.status_code == 200:
                    from bs4 import BeautifulSoup
                    soup = BeautifulSoup(response.content, 'xml')
                    urls = [loc.text for loc in soup.find_all("loc")]
        except Exception:
            pass
            
        return urls
