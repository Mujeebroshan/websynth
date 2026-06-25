from typing import Optional, Dict, List
from pydantic import BaseModel, Field

class PageData(BaseModel):
    url: str
    title: Optional[str] = None
    meta_tags: Dict[str, str] = Field(default_factory=dict)
    html_content: str = ""
    markdown_content: str = ""
    css_content: str = ""
    screenshot_path: Optional[str] = None
    linked_stylesheets: List[str] = Field(default_factory=list)
    inline_scripts: List[str] = Field(default_factory=list)
