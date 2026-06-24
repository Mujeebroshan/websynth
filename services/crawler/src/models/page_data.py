from typing import Optional, Dict, Any, List
from pydantic import BaseModel

class PageData(BaseModel):
    url: str
    title: Optional[str] = None
    meta_tags: Dict[str, str] = {}
    html_content: str = ""
    markdown_content: str = ""
    css_content: str = ""
