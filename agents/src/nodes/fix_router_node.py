from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool

async def fix_router(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 60, "Routing to fix strategy...")
    
    updates = {"stage": "fix_routed"}
    
    classifications = [e for e in state.get("visual_findings", []) if e.get("node") == "error_classifier"]
    if classifications:
        category = classifications[-1].get("category", "layout")
        await ws.broadcast_progress(state["job_id"], "CORRECT", 70, f"Selected {category} fixer.")
        # We could set a specific fixer strategy in state here
        
    return updates
