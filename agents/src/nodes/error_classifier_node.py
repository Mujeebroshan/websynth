from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool
import litellm
import os

async def error_classifier(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 40, "Classifying visual errors...")
    
    updates = {"stage": "errors_classified"}
    visual_findings = state.get("visual_findings", [])
    has_visual_errors = any(e.get("node") == "visual_diff" for e in visual_findings)
    
    if has_visual_errors:
        visual_errors = [e.get("message", "") for e in visual_findings if e.get("node") == "visual_diff"]
        prompt = f"Classify the following visual errors into one of these categories: layout, color, animation, spacing, typography. Errors: {visual_errors}"
        
        try:
            litellm.api_base = os.getenv("LITELLM_API_BASE", "http://llm-gateway:4000")
            response = await litellm.acompletion(
                model=os.getenv("VISION_MODEL", "vision-primary"),
                messages=[{"role": "user", "content": prompt}]
            )
            detected = response.choices[0].message.content.strip().lower()
            valid_categories = ["layout", "color", "animation", "spacing", "typography"]
            
            category = next((c for c in valid_categories if c in detected), "layout")
                
            updates["visual_findings"] = visual_findings + [{"node": "error_classifier", "type": "classification", "category": category}]
            await ws.broadcast_progress(state["job_id"], "CORRECT", 50, f"Error classified as: {category}")
        except Exception as e:
            updates["visual_findings"] = visual_findings + [{"node": "error_classifier", "type": "classification", "category": "layout"}]
            await ws.broadcast_progress(state["job_id"], "CORRECT", 50, f"Error classification failed: {str(e)}")
            
    else:
        await ws.broadcast_progress(state["job_id"], "CORRECT", 50, "No visual errors to classify.")
        
    return updates
