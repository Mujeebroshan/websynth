import os
import io
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
from typing import Optional
from minio import Minio
from src.crawlers.crawler_factory import get_crawler

app = FastAPI(title="WebSynth Crawler Service", version="0.1.0")

try:
    minio_client = Minio(
        os.getenv("MINIO_ENDPOINT", "minio:9000"),
        access_key=os.getenv("MINIO_ACCESS_KEY", "admin"),
        secret_key=os.getenv("MINIO_SECRET_KEY", "admin123"),
        secure=False
    )
    if not minio_client.bucket_exists("websynth-assets"):
        minio_client.make_bucket("websynth-assets")
except Exception as e:
    print(f"Failed to initialize MinIO: {e}")
    minio_client = None

class CrawlRequest(BaseModel):
    url: Optional[HttpUrl] = None
    image_base64: Optional[str] = None
    project_id: str = "default_project"
    mode: str = "playwright"
    
class CrawlResponse(BaseModel):
    status: str
    message: str
    result_path: Optional[str] = None

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "crawler"}

@app.post("/crawl", response_model=CrawlResponse)
async def crawl(request: CrawlRequest):
    if not request.url and not request.image_base64:
        raise HTTPException(status_code=400, detail="Must provide either url or image_base64")
        
    try:
        # Since crawler_factory handles mode, we can pass it (though factory might need update to accept mode)
        # For now, let's just get the default crawler from our factory or static if requested
        crawler = get_crawler(url=str(request.url) if request.url else None, is_image=bool(request.image_base64))
        
        if request.image_base64:
            result = await crawler.process_image(request.image_base64, request.project_id)
        else:
            result = await crawler.crawl(str(request.url), request.project_id)
            
        object_name = f"{request.project_id}/crawl_result.json"
        
        if minio_client:
            json_data = result.model_dump_json().encode('utf-8')
            minio_client.put_object(
                "websynth-assets",
                object_name,
                io.BytesIO(json_data),
                length=len(json_data),
                content_type="application/json"
            )
            result.storage_path = f"minio://websynth-assets/{object_name}"
            
        return CrawlResponse(status="success", message="Crawl completed", result_path=result.storage_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8001, reload=True)
