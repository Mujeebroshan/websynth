from src.state.pipeline_state import PipelineState
from src.tools.db_tool import DBTool
from src.tools.websocket_tool import WebSocketTool

async def checkpoint(state: PipelineState) -> dict:
    db = DBTool()
    ws = WebSocketTool()
    
    # We update the job status in PostgreSQL as completed
    await db.update_job_status(state["job_id"], "completed")
    await ws.broadcast_progress(state["job_id"], "FINISHED", 100, "Pipeline completed successfully.")
    
    return {"stage": "finished"}
