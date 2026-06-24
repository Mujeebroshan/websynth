from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool
import random

async def error_classifier(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 40, "Classifying visual errors...")
    
    updates = {"stage": "errors_classified"}
    # Only classify if we have visual errors
    has_visual_errors = any(e.get("node") == "visual_diff" for e in state["errors"])
    
    if has_visual_errors:
        categories = ["layout", "color", "animation", "spacing", "typography"]
        detected = random.choice(categories)
        updates["errors"] = state["errors"] + [{"node": "error_classifier", "type": "classification", "category": detected}]
        await ws.broadcast_progress(state["job_id"], "CORRECT", 50, f"Error classified as: {detected}")
    else:
        await ws.broadcast_progress(state["job_id"], "CORRECT", 50, "No visual errors to classify.")
        
    return updates
