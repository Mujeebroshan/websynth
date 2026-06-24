from typing import List, Dict, Optional, Any
from pydantic import BaseModel

class AssetManifest(BaseModel):
    images: List[str] = []
    fonts: List[str] = []
    svg_icons: List[str] = []
    css_files: List[str] = []
    js_files: List[str] = []
