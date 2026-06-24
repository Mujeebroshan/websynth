from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool

async def websocket_progress(state: PipelineState) -> dict:
    # A generic node to broadcast current state if used in the graph explicitly.
    # In practice, nodes broadcast their own progress.
    ws = WebSocketTool()
    await ws.broadcast_progress(
        state["job_id"], 
        state.get("stage", "UNKNOWN").upper(), 
        0, 
        f"Entered stage: {state.get('stage')}"
    )
    return {}
