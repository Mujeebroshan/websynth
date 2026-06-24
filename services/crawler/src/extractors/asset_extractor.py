from bs4 import BeautifulSoup
from urllib.parse import urljoin
from src.models.asset_manifest import AssetManifest

class AssetExtractor:
    def extract(self, html: str, base_url: str) -> AssetManifest:
        soup = BeautifulSoup(html, 'html.parser')
        assets = AssetManifest()
        
        for img in soup.find_all('img'):
            src = img.get('src')
            if src:
                assets.images.append(urljoin(base_url, src))
                
        for link in soup.find_all('link', rel='stylesheet'):
            href = link.get('href')
            if href:
                assets.css_files.append(urljoin(base_url, href))
                
        for script in soup.find_all('script'):
            src = script.get('src')
            if src:
                assets.js_files.append(urljoin(base_url, src))
                
        for link in soup.find_all('link', rel='preload', as_='font'):
            href = link.get('href')
            if href:
                assets.fonts.append(urljoin(base_url, href))
                
        return assets
