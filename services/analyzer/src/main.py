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
    model: Optional[str] = None
    api_key: Optional[str] = None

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
        from src.analyzers.animation_analyzer import AnimationAnalyzer
        from src.analyzers.component_analyzer import ComponentAnalyzer
        from src.analyzers.design_token_analyzer import DesignTokenAnalyzer
        from src.analyzers.layout_analyzer import LayoutAnalyzer
        from src.analyzers.color_analyzer import ColorAnalyzer
        from src.analyzers.typography_analyzer import TypographyAnalyzer
        from src.analyzers.interaction_analyzer import InteractionAnalyzer
        from src.models.analysis_result import AnalysisResult

        comp_analyzer = ComponentAnalyzer(model=request.model, api_key=request.api_key)
        token_analyzer = DesignTokenAnalyzer(model=request.model, api_key=request.api_key)
        anim_analyzer = AnimationAnalyzer(model=request.model, api_key=request.api_key)
        layout_analyzer = LayoutAnalyzer(model=request.model, api_key=request.api_key)
        color_analyzer = ColorAnalyzer(model=request.model, api_key=request.api_key)
        typo_analyzer = TypographyAnalyzer(model=request.model, api_key=request.api_key)
        interaction_analyzer = InteractionAnalyzer(model=request.model, api_key=request.api_key)

        import asyncio

        # Gather results sequentially with rate limit delay for free tier APIs (5 RPM)
        rate_limit_delay = 13 if (not request.model or "gemini" in request.model) else 0

        component_tree = await comp_analyzer.analyze(crawl_data)
        if rate_limit_delay: await asyncio.sleep(rate_limit_delay)
        
        # Design tokens combine three analyzers
        base_tokens = await token_analyzer.analyze(crawl_data)
        if rate_limit_delay: await asyncio.sleep(rate_limit_delay)
        
        colors = await color_analyzer.analyze(crawl_data)
        if rate_limit_delay: await asyncio.sleep(rate_limit_delay)
        
        typography = await typo_analyzer.analyze(crawl_data)
        if rate_limit_delay: await asyncio.sleep(rate_limit_delay)
        
        # Update base tokens with specialized analyzer outputs
        if colors:
            base_tokens.colors.update(colors)
        if typography:
            base_tokens.typography.update(typography)
            
        animations = await anim_analyzer.analyze(crawl_data)
        if rate_limit_delay: await asyncio.sleep(rate_limit_delay)
        
        layout = await layout_analyzer.analyze(crawl_data)
        if rate_limit_delay: await asyncio.sleep(rate_limit_delay)
        
        interactions = await interaction_analyzer.analyze(crawl_data)

        # Merge layout into interaction map
        interaction_map = []
        if isinstance(layout, list):
            interaction_map.extend(layout)
        if isinstance(interactions, list):
            interaction_map.extend(interactions)

        analysis_result = AnalysisResult(
            project_id=request.project_id,
            component_tree=component_tree,
            design_tokens=base_tokens,
            animation_inventory=animations,
            interaction_map=interaction_map
        )

        # 3. Save AnalysisResult to MinIO
        output_object_name = f"{request.project_id}/analysis_result.json"
        json_data = analysis_result.model_dump_json().encode('utf-8')
        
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
