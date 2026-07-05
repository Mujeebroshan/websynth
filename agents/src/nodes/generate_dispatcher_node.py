from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool
import httpx

async def generate_dispatcher(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "GENERATE", 10, "Dispatching generation job...")
    
    payload = {
        "analysis_result_path": state.get("analysis_result_path", ""),
        "project_id": state["project_id"],
        "output_format": state["output_format"],
        "job_id": state["job_id"],
        "model": state.get("codegen_model"),
        "api_key": state.get("codegen_api_key")
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post("http://generator:8003/generate", json=payload)
        response.raise_for_status()
    
    updates = {
        "stage": "generate_dispatched"
    }
    
    return updates
