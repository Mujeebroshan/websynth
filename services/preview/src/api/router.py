from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Dict, Any, Optional
from ..core.sandbox import SandboxManager

api_router = APIRouter()
sandbox_manager = SandboxManager()

class PreviewRequest(BaseModel):
    project_id: str
    output_format: str  # "nextjs" or "html"
    files: Dict[str, str]  # mapping of relative filepath to file content

class PreviewResponse(BaseModel):
    project_id: str
    preview_url: str
    sandbox_id: str
    status: str

@api_router.post("/preview", response_model=PreviewResponse)
async def start_preview(request: PreviewRequest, background_tasks: BackgroundTasks):
    try:
        sandbox_id = await sandbox_manager.create_sandbox(
            project_id=request.project_id,
            output_format=request.output_format,
            files=request.files
        )
        
        preview_url = sandbox_manager.get_preview_url(sandbox_id)
        
        return PreviewResponse(
            project_id=request.project_id,
            preview_url=preview_url,
            sandbox_id=sandbox_id,
            status="starting"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/preview/{sandbox_id}/status")
async def get_preview_status(sandbox_id: str):
    status = sandbox_manager.get_sandbox_status(sandbox_id)
    if not status:
        raise HTTPException(status_code=404, detail="Sandbox not found")
    return status

@api_router.delete("/preview/{sandbox_id}")
async def stop_preview(sandbox_id: str):
    success = await sandbox_manager.stop_sandbox(sandbox_id)
    if not success:
        raise HTTPException(status_code=404, detail="Sandbox not found")
    return {"status": "stopped"}
