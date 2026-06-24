from bs4 import BeautifulSoup

class MetaExtractor:
    def extract(self, html: str) -> dict:
        soup = BeautifulSoup(html, 'html.parser')
        meta_data = {"title": "", "description": "", "og_tags": {}}
        
        if soup.title and soup.title.string:
            meta_data["title"] = soup.title.string.strip()
            
        for meta in soup.find_all('meta'):
            name = meta.get('name')
            property_attr = meta.get('property')
            content = meta.get('content')
            
            if name == 'description' and content:
                meta_data["description"] = content
                
            if property_attr and property_attr.startswith('og:') and content:
                meta_data["og_tags"][property_attr] = content
                
        return meta_data
