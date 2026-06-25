from bs4 import BeautifulSoup

class JavascriptExtractor:
    def extract(self, html: str) -> list:
        scripts = []
        if not html:
            return scripts
            
        try:
            soup = BeautifulSoup(html, 'html.parser')
            for script in soup.find_all('script'):
                src = script.get('src')
                if src:
                    scripts.append(src)
                elif script.string:
                    # Could extract inline script here if needed, but for now just returning sources
                    pass
        except Exception:
            pass
            
        return scripts
