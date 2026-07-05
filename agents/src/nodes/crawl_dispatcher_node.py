from src.state.pipeline_state import PipelineState
from src.tools.http_tool import HttpTool
from src.tools.websocket_tool import WebSocketTool

async def crawl_dispatcher(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CRAWL", 10, "Dispatching crawl job...")
    
    http = HttpTool()
    payload = {
        "url": state.get("url"), 
        "image_base64": state.get("image_base64"),
        "project_id": state["project_id"]
    }
    response = await http.post("http://crawler:8001/crawl", payload, timeout=120)
    
    updates = {"stage": "crawl_dispatched"}
    if response and response.get("status") == "success":
        updates["crawl_result_path"] = response.get("result_path")
        await ws.broadcast_progress(state["job_id"], "CRAWL", 50, "Crawl job completed by crawler service.")
    else:
        updates["pipeline_errors"] = state.get("pipeline_errors", []) + [{"node": "crawl_dispatcher", "error": "Crawl dispatch failed"}]
        
    return updates
