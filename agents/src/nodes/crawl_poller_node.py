import asyncio
from src.state.pipeline_state import PipelineState
from src.tools.minio_tool import MinioTool
from src.tools.websocket_tool import WebSocketTool

async def crawl_poller(state: PipelineState) -> dict:
    ws = WebSocketTool()
    minio = MinioTool()
    
    path = state.get("crawl_result_path")
    if not path:
        # Fallback if not set by dispatcher
        path = f"{state['project_id']}/crawl_result.json"
        
    for _ in range(30):
        if minio.object_exists(path):
            await ws.broadcast_progress(state["job_id"], "CRAWL", 100, "CrawlResult confirmed in MinIO.")
            return {"crawl_result_path": path, "stage": "crawl_completed"}
        await asyncio.sleep(2)
        
    errors = state["errors"] + [{"node": "crawl_poller", "error": "Timeout waiting for CrawlResult in MinIO"}]
    return {"errors": errors}
