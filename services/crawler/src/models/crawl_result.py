from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field
from .page_data import PageData
from .asset_manifest import AssetManifest

class CrawlResult(BaseModel):
    project_id: str
    page_data: PageData
    assets: AssetManifest
    screenshot_base64: Optional[str] = None
    css_variables: Dict[str, str] = Field(default_factory=dict)
    detected_animations: List[Dict[str, Any]] = Field(default_factory=list)
    detected_libraries: List[str] = Field(default_factory=list)
    breakpoints: List[str] = Field(default_factory=list)
    computed_styles: Dict[str, Any] = Field(default_factory=dict)
    design_tokens: Dict[str, Any] = Field(default_factory=dict)
    animations: Dict[str, Any] = Field(default_factory=dict)
    storage_path: Optional[str] = None
