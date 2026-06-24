from bs4 import BeautifulSoup
import httpx
from urllib.parse import urljoin

class CssExtractor:
    async def extract(self, html: str, base_url: str) -> str:
        soup = BeautifulSoup(html, 'html.parser')
        css_parts = []
        
        for style in soup.find_all('style'):
            if style.string:
                css_parts.append(style.string)
                
        async with httpx.AsyncClient(timeout=10.0) as client:
            for link in soup.find_all('link', rel='stylesheet'):
                href = link.get('href')
                if href:
                    full_url = urljoin(base_url, href)
                    try:
                        response = await client.get(full_url)
                        if response.status_code == 200:
                            css_parts.append(response.text)
                    except Exception:
                        pass
                        
        return "\\n".join(css_parts)
