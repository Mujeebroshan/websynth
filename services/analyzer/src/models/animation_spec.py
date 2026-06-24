from pydantic import BaseModel
from typing import Literal, Dict, Any

class AnimationSpec(BaseModel):
    id: str
    target_component_id: str
    tier: Literal["CSS", "Motion", "GSAP"]
    trigger: Literal["hover", "click", "scroll", "load", "continuous"]
    properties: Dict[str, Any] = {}
