from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool
from src.nodes.scorers.html_scorer import score_html
from src.nodes.scorers.react_scorer import score_react

async def fidelity_scorer(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 95, "Scoring fidelity vs original...")
    
    gen_code = state.get("generated_code", "")
    target_framework = state.get("target_framework", "react")
    
    if target_framework == "react":
        new_score = score_react(gen_code)
    else:
        new_score = score_html(gen_code)
        
    history = state.get("score_history", [])
    new_history = history + [new_score]
    
    updates = {
        "stage": "scored",
        "score": new_score,
        "score_history": new_history
    }
    
    await ws.broadcast_progress(state["job_id"], "CORRECT", 100, f"Fidelity score: {new_score:.2f}/100")
    return updates
