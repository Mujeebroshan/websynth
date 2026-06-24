from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool
import random

async def fidelity_scorer(state: PipelineState) -> dict:
    ws = WebSocketTool()
    await ws.broadcast_progress(state["job_id"], "CORRECT", 95, "Scoring fidelity vs original...")
    
    # Mocking score progression: typically increases with each iteration
    current_score = state.get("score", 0.0)
    improvement = random.uniform(2.0, 10.0)
    new_score = min(100.0, current_score + improvement)
    
    # To test exit conditions, let's bump the score higher on first pass
    if current_score == 0.0:
        new_score = random.uniform(85.0, 96.0)
        
    history = state.get("score_history", [])
    new_history = history + [new_score]
    
    updates = {
        "stage": "scored",
        "score": new_score,
        "score_history": new_history
    }
    
    await ws.broadcast_progress(state["job_id"], "CORRECT", 100, f"Fidelity score: {new_score:.2f}/100")
    return updates
