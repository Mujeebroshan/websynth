from pydantic import BaseModel
from typing import Dict, Any

class DesignTokens(BaseModel):
    colors: Dict[str, str] = {}
    typography: Dict[str, Any] = {}
    spacing: Dict[str, str] = {}
