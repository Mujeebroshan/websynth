from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class PageDataContract(BaseModel):
    url: str
    title: str = ""
    meta_tags: Dict[str, str] = Field(default_factory=dict)
    html_content: str = ""
    markdown_content: str = ""
    css_content: str = ""
    screenshot_path: Optional[str] = None
    linked_stylesheets: List[str] = Field(default_factory=list)
    inline_scripts: List[str] = Field(default_factory=list)

class AssetManifestContract(BaseModel):
    images: List[str] = Field(default_factory=list)
    videos: List[str] = Field(default_factory=list)
    video_posters: List[str] = Field(default_factory=list)
    embeds: List[str] = Field(default_factory=list)
    css_files: List[str] = Field(default_factory=list)
    js_files: List[str] = Field(default_factory=list)

class CrawlResultContract(BaseModel):
    project_id: str
    page_data: PageDataContract
    assets: AssetManifestContract
    screenshot_base64: Optional[str] = None
    css_variables: Dict[str, str] = Field(default_factory=dict)
    detected_animations: List[Dict[str, Any]] = Field(default_factory=list)
    detected_libraries: List[str] = Field(default_factory=list)
    breakpoints: List[str] = Field(default_factory=list)
    computed_styles: Dict[str, Any] = Field(default_factory=dict)
    storage_path: str = ""

class AnalysisResultContract(BaseModel):
    project_id: str
    components: List[Dict[str, Any]] = Field(default_factory=list)
    design_tokens: Dict[str, Any] = Field(default_factory=dict)
    typography: Dict[str, Any] = Field(default_factory=dict)
    colors: Dict[str, Any] = Field(default_factory=dict)
    interactions: List[Dict[str, Any]] = Field(default_factory=list)
    animations: List[Dict[str, Any]] = Field(default_factory=list)

class GenerationResultContract(BaseModel):
    project_id: str
    code: str
    patched_code: Optional[str] = None
    storage_path: str = ""
