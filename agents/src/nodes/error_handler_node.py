from src.state.pipeline_state import PipelineState
from src.tools.db_tool import DBTool
from src.tools.websocket_tool import WebSocketTool

async def error_handler(state: PipelineState) -> dict:
    db = DBTool()
    ws = WebSocketTool()
    
    await db.update_job_status(state["job_id"], "failed")
    
    pipeline_errors = state.get("pipeline_errors", [])
    last_error = pipeline_errors[-1] if pipeline_errors else {"error": "Unknown error"}
    await ws.broadcast_progress(state["job_id"], "FAILED", 100, f"Pipeline failed: {last_error.get('error')}")
    
    return {"stage": "failed"}
