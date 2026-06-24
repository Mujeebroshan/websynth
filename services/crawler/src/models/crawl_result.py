from typing import Dict, Any, Optional
from pydantic import BaseModel
from .page_data import PageData
from .asset_manifest import AssetManifest

class CrawlResult(BaseModel):
    project_id: str
    page_data: PageData
    assets: AssetManifest
    design_tokens: Dict[str, Any] = {}
    animations: Dict[str, Any] = {}
    storage_path: Optional[str] = None
