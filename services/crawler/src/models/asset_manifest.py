from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field

class AssetManifest(BaseModel):
    images: List[str] = Field(default_factory=list)
    videos: List[str] = Field(default_factory=list)
    video_posters: List[str] = Field(default_factory=list)
    embeds: List[str] = Field(default_factory=list)
    fonts: List[str] = Field(default_factory=list)
    svg_icons: List[str] = Field(default_factory=list)
    css_files: List[str] = Field(default_factory=list)
    js_files: List[str] = Field(default_factory=list)
