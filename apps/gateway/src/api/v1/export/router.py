from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from .dependencies import get_zip_builder, get_project_files_mock
from ....services.zip_builder import ZipBuilderService
import io

router = APIRouter()

@router.get("/{project_id}/zip")
async def download_project_zip(
    project_id: str,
    format: str = "nextjs",
    zip_builder: ZipBuilderService = Depends(get_zip_builder)
):
    files = get_project_files_mock(project_id)
    if not files:
        raise HTTPException(status_code=404, detail="Project or files not found")
        
    zip_buffer = zip_builder.create_project_zip(project_id, files, format)
    
    return StreamingResponse(
        zip_buffer, 
        media_type="application/zip", 
        headers={
            "Content-Disposition": f"attachment; filename=websynth-export-{project_id}.zip"
        }
    )
