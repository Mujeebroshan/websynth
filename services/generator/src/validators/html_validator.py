from bs4 import BeautifulSoup

def validate_html(html_code: str) -> bool:
    try:
        soup = BeautifulSoup(html_code, "html.parser")
        return bool(soup.find())
    except Exception:
        return False
