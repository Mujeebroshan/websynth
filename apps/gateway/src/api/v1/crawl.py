import httpx
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from src.core.database import get_db
from src.models.job import Job

router = APIRouter()

class CrawlRequest(BaseModel):
    url: str
    project_id: str
    output_format: str = "html"

@router.post("")
async def start_crawl(req: CrawlRequest, db: AsyncSession = Depends(get_db)):
    # 1. Create job record in PostgreSQL
    # If project_id is not an integer, we set it to None to avoid FK constraint issues,
    # but we still pass the original string project_id to the agents service.
    db_project_id = None
    if req.project_id.isdigit():
        db_project_id = int(req.project_id)
        
    job = Job(project_id=db_project_id, status="pending")
    db.add(job)
    await db.commit()
    await db.refresh(job)
    
    job_id_str = str(job.id)
    
    # 2. Call agents:8004/run
    agents_url = "http://agents:8004/run"
    payload = {
        "job_id": job_id_str,
        "url": req.url,
        "project_id": req.project_id,
        "output_format": req.output_format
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
