from pydantic import BaseModel
from datetime import datetime, timezone
from typing import Optional

class ProgressEvent(BaseModel):
    job_id: str
    stage: str
    progress: int
    message: str
    timestamp: Optional[str] = None
    
    def dict(self, *args, **kwargs):
        d = super().dict(*args, **kwargs)
        if not d.get("timestamp"):
            d["timestamp"] = datetime.now(timezone.utc).isoformat()
        return d
