from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool
import httpx
import os

async def apply_fix(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 80, "Applying fixes to generated code...")
    
    generator_url = os.getenv("GENERATOR_URL", "http://generator:8003")
    
    updates = {
        "stage": "fix_applied",
        "iterations": state.get("iterations", 0) + 1
    }
    
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            payload = {
                "project_id": state["project_id"],
                "code": state.get("generated_code", ""),
                "errors": state.get("visual_findings", []),
                "framework": state.get("target_framework", "react"),
                "model": state.get("codegen_model"),
                "api_key": state.get("codegen_api_key")
            }
            response = await client.post(f"{generator_url}/generate/partial", json=payload)
            if response.status_code == 200:
                data = response.json()
                updates["generated_code"] = data.get("patched_code", data.get("code", state.get("generated_code", "")))
                await ws.broadcast_progress(state["job_id"], "CORRECT", 90, f"Fixes applied via Generator. Iteration {updates['iterations']}.")
            else:
                await ws.broadcast_progress(state["job_id"], "CORRECT", 90, f"Generator error: {response.status_code}")
    except Exception as e:
        await ws.broadcast_progress(state["job_id"], "CORRECT", 90, f"Failed to apply fix: {str(e)}")

    return updates
