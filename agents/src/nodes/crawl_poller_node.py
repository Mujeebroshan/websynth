import asyncio
from src.state.pipeline_state import PipelineState
from src.tools.minio_tool import MinioTool
from src.tools.websocket_tool import WebSocketTool

async def crawl_poller(state: PipelineState) -> dict:
    ws = WebSocketTool()
    minio = MinioTool()
    
    path = state.get("crawl_result_path")
    if not path:
        path = f"{state['project_id']}/crawl_result.json"
        
    for _ in range(30):
        if minio.object_exists(path):
            await ws.broadcast_progress(state["job_id"], "CRAWL", 100, "CrawlResult confirmed in MinIO.")
            
            data = minio.read_json(path)
            orig_screenshot = None
            if data:
                if "page_data" in data and "screenshot_path" in data["page_data"] and data["page_data"]["screenshot_path"]:
                    orig_screenshot = data["page_data"]["screenshot_path"]
                elif "screenshot_base64" in data and data["screenshot_base64"]:
                    orig_screenshot = data["screenshot_base64"]
                
            return {
                "crawl_result_path": path, 
                "original_screenshot": orig_screenshot,
                "stage": "crawl_completed"
            }
        await asyncio.sleep(2)
        
    pipeline_errors = state.get("pipeline_errors", []) + [{"node": "crawl_poller", "error": "Timeout waiting for CrawlResult in MinIO"}]
    return {"pipeline_errors": pipeline_errors}
