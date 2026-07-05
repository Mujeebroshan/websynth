from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.core.database import get_db
from src.models.job import Job
import os
from minio import Minio
import json

router = APIRouter()

def get_minio_client():
    try:
        return Minio(
            os.getenv("MINIO_ENDPOINT", "minio:9000"),
            access_key=os.getenv("MINIO_ACCESS_KEY", "admin"),
            secret_key=os.getenv("MINIO_SECRET_KEY", "admin123"),
            secure=False
        )
    except Exception:
        return None

@router.get("/{job_id}")
async def get_job(job_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Job).where(Job.id == job_id))
    job = result.scalar_one_or_none()
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
        
    return {
        "job_id": job.id,
        "status": job.status,
        "project_id": job.project_id,
        "result_data": job.result_data,
        "created_at": job.created_at,
        "updated_at": job.updated_at
    }

@router.get("/{job_id}/analysis")
async def get_job_analysis(job_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Job).where(Job.id == job_id))
    job = result.scalar_one_or_none()
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
        
    project_id = job.project_id if job.project_id else "tmp-123" # fallback
    if job.project_id is None:
        # Check if we can infer from logs or just use tmp-123 for now
        pass
        
    # Specifically for the hardcoded 'tmp-123' in crawl endpoint if project_id is not int
    project_id_str = str(job.project_id) if job.project_id else "tmp-123"

    minio_client = get_minio_client()
    if not minio_client:
        raise HTTPException(status_code=500, detail="MinIO client not configured")
        
    object_name = f"{project_id_str}/analysis_result.json"
    try:
        response = minio_client.get_object("websynth-assets", object_name)
        data = json.loads(response.read().decode('utf-8'))
        response.close()
        response.release_conn()
        return data
    except Exception as e:
        # If it doesn't exist, return empty fallback
        return {
            "project_id": project_id_str,
            "component_tree": {"id": "root", "type": "div", "props": {}, "children": []},
            "design_tokens": {"colors": {}, "typography": {}, "spacing": {}},
            "animation_inventory": [],
            "interaction_map": []
        }
