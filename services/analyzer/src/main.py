import os
import io
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from minio import Minio

# We will import our vision and analyzers here
from src.vision.gemini_vision import GeminiVisionClient

app = FastAPI(title="WebSynth Analyzer Service", version="0.1.0")

try:
    minio_client = Minio(
        os.getenv("MINIO_ENDPOINT", "minio:9000"),
        access_key=os.getenv("MINIO_ACCESS_KEY", "admin"),
        secret_key=os.getenv("MINIO_SECRET_KEY", "admin123"),
        secure=False
    )
except Exception as e:
    print(f"Failed to initialize MinIO: {e}")
    minio_client = None

class AnalyzeRequest(BaseModel):
    crawl_result_path: str  # e.g., minio://websynth-assets/default/crawl_result.json
    project_id: str

class AnalyzeResponse(BaseModel):
    status: str
    message: str
    result_path: Optional[str] = None

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "analyzer"}

@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    if not minio_client:
        raise HTTPException(status_code=500, detail="MinIO client not configured")
        
    try:
        # 1. Fetch CrawlResult from MinIO
        if not request.crawl_result_path.startswith("minio://"):
            raise HTTPException(status_code=400, detail="Invalid crawl_result_path format")
            
        parts = request.crawl_result_path.replace("minio://", "").split("/")
        bucket_name = parts[0]
        object_name = "/".join(parts[1:])
        
        response = minio_client.get_object(bucket_name, object_name)
        crawl_data = json.loads(response.read().decode('utf-8'))
        response.close()
        response.release_conn()

        # 2. Process with Vision Client and Analyzers
        vision_client = GeminiVisionClient()
        # In a real pipeline, we'd pass crawl_data into a master Analyzer workflow
        # that coordinates all 8 analyzers and the animation pipeline.
        
        # Stubbing the AnalysisResult structure:
        analysis_result = {
            "project_id": request.project_id,
            "component_tree": {"id": "root", "type": "Root", "children": []},
            "design_tokens": {"colors": {}, "typography": {}, "spacing": {}},
            "animation_inventory": [],
            "interaction_map": []
        }

        # 3. Save AnalysisResult to MinIO
        output_object_name = f"{request.project_id}/analysis_result.json"
        json_data = json.dumps(analysis_result).encode('utf-8')
        
        minio_client.put_object(
            bucket_name,
            output_object_name,
            io.BytesIO(json_data),
            length=len(json_data),
            content_type="application/json"
        )
        
        result_path = f"minio://{bucket_name}/{output_object_name}"
        return AnalyzeResponse(status="success", message="Analysis completed", result_path=result_path)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8002, reload=True)
