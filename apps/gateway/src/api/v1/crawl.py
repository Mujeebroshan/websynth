import httpx
from fastapi import APIRouter, Depends, HTTPException, Form, UploadFile, File
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_db
from src.models.job import Job

router = APIRouter()

@router.post("")
async def start_crawl(
    url: Optional[str] = Form(None),
    project_id: str = Form("tmp-123"),
    output_format: str = Form("html"),
    vision_model: Optional[str] = Form(None),
    vision_api_key: Optional[str] = Form(None),
    codegen_model: Optional[str] = Form(None),
    codegen_api_key: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db)
):
    # 1. Create job record in PostgreSQL
    # If project_id is not an integer, we set it to None to avoid FK constraint issues,
    # but we still pass the original string project_id to the agents service.
    db_project_id = None
    if project_id and project_id.isdigit():
        db_project_id = int(project_id)
        
    job = Job(project_id=db_project_id, status="pending")
    db.add(job)
    await db.commit()
    await db.refresh(job)
    
    job_id_str = str(job.id)
    
    import base64
    image_base64 = None
    if file:
        content = await file.read()
        image_base64 = base64.b64encode(content).decode('utf-8')
    
    # 2. Call agents:8004/run
    agents_url = "http://agents:8004/run"
    payload = {
        "job_id": job_id_str,
        "url": url,
        "image_base64": image_base64,
        "project_id": project_id,
        "output_format": output_format,
        "vision_model": vision_model,
        "vision_api_key": vision_api_key,
        "codegen_model": codegen_model,
        "codegen_api_key": codegen_api_key,
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(agents_url, json=payload, timeout=5.0)
            response.raise_for_status()
        except Exception as e:
            # If agents service fails to accept the job, update status
            job.status = "failed"
            await db.commit()
            raise HTTPException(status_code=500, detail=f"Failed to trigger agents pipeline: {str(e)}")
            
    return {"job_id": job_id_str, "status": "queued"}
