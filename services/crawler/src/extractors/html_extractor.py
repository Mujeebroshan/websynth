from bs4 import BeautifulSoup, Comment

class HtmlExtractor:
    def extract(self, html: str) -> str:
        soup = BeautifulSoup(html, 'html.parser')
        
        for tag in soup(['script', 'noscript', 'style', 'iframe']):
            tag.decompose()
            
        for tag in soup(['svg']):
            tag.clear()
            
        for comment in soup.find_all(text=lambda text: isinstance(text, Comment)):
            comment.extract()
            
        return soup.prettify()
