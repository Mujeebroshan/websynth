from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from .component_spec import ComponentSpec
from .design_tokens import DesignTokens
from .animation_spec import AnimationSpec

class AnalysisResult(BaseModel):
    project_id: str
    component_tree: ComponentSpec
    design_tokens: DesignTokens
    animation_inventory: List[AnimationSpec] = []
    interaction_map: List[Dict[str, Any]] = []
