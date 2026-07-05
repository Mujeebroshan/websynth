from src.state.pipeline_state import PipelineState
from src.tools.http_tool import HttpTool
from src.tools.websocket_tool import WebSocketTool

async def analyze_dispatcher(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "ANALYZE", 10, "Dispatching analysis job...")
    
    http = HttpTool()
    payload = {
        "project_id": state["project_id"], 
        "crawl_result_path": state["crawl_result_path"],
        "model": state.get("vision_model"),
        "api_key": state.get("vision_api_key")
    }
    response = await http.post("http://analyzer:8002/analyze", payload, timeout=300)
    
    updates = {"stage": "analyze_dispatched"}
    if response and response.get("status") == "success":
        updates["analysis_result_path"] = response.get("result_path")
        await ws.broadcast_progress(state["job_id"], "ANALYZE", 50, "Analysis job completed by analyzer service.")
    else:
        updates["pipeline_errors"] = state.get("pipeline_errors", []) + [{"node": "analyze_dispatcher", "error": "Analyze dispatch failed"}]
        
    return updates
