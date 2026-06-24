from src.state.pipeline_state import PipelineState
from src.tools.vision_tool import VisionTool
from src.tools.websocket_tool import WebSocketTool

async def visual_diff(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 10, "Performing visual diff...")
    
    vision = VisionTool()
    orig_ss = state.get("original_screenshot")
    gen_ss = state.get("generated_screenshot")
    
    updates = {"stage": "visual_diff_completed"}
    
    if orig_ss and gen_ss:
        diff_result = await vision.compare_images(orig_ss, gen_ss)
        
        if "error" in diff_result.lower():
            updates["errors"] = state["errors"] + [{"node": "visual_diff", "type": "visual", "message": diff_result}]
            await ws.broadcast_progress(state["job_id"], "CORRECT", 30, f"Visual diff failed: {diff_result}")
        else:
            # We assume it returns an analysis. We check if it says there are differences.
            if "difference" in diff_result.lower() or "missing" in diff_result.lower():
                updates["errors"] = state["errors"] + [{"node": "visual_diff", "type": "visual", "message": diff_result}]
                await ws.broadcast_progress(state["job_id"], "CORRECT", 30, "Visual diff found variances. Escalated to Gemini.")
            else:
                await ws.broadcast_progress(state["job_id"], "CORRECT", 30, "Visual diff acceptable.")
    else:
        updates["errors"] = state["errors"] + [{"node": "visual_diff", "type": "visual", "message": "Missing screenshot for comparison"}]
        await ws.broadcast_progress(state["job_id"], "CORRECT", 30, "Skipped diff due to missing screenshots.")
        
    return updates
