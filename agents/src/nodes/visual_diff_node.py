from src.state.pipeline_state import PipelineState
from src.tools.vision_tool import VisionTool
from src.tools.websocket_tool import WebSocketTool
import random

async def visual_diff(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 10, "Performing visual diff...")
    
    # In a real implementation, we would extract base64 images of the original and generated UI.
    # Here we mock the diff output based on the phase milestone requirements
    # pixel diff (resemblejs/pixelmatch) + Gemini vision diff
    
    vision = VisionTool()
    # Mocking images for now to satisfy pipeline testing
    # diff_result = await vision.compare_images(orig_base64, gen_base64)
    
    # Mock diff logic
    diff_percentage = random.uniform(2.0, 15.0)
    
    updates = {"stage": "visual_diff_completed"}
    if diff_percentage > 5.0:
        # Simulate an error found by vision
        updates["errors"] = state["errors"] + [{"node": "visual_diff", "type": "visual", "message": "Diff > 5%"}]
        await ws.broadcast_progress(state["job_id"], "CORRECT", 30, f"Visual diff found {diff_percentage:.2f}% variance. Escalated to Gemini.")
    else:
        await ws.broadcast_progress(state["job_id"], "CORRECT", 30, f"Visual diff acceptable: {diff_percentage:.2f}%.")
        
    return updates
