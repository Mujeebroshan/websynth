from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class ComponentSpec(BaseModel):
    id: str
    type: str
    props: Dict[str, Any] = {}
    children: List['ComponentSpec'] = []
