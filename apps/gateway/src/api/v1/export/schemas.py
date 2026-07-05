from pydantic import BaseModel
from typing import Dict, Optional

class ExportRequest(BaseModel):
    format: str = "nextjs"
    # Additional configuration can go here

class ExportResponse(BaseModel):
    download_url: str
    project_id: str
