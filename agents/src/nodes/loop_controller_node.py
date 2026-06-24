from src.state.pipeline_state import PipelineState

def loop_controller(state: PipelineState) -> str:
    """
    Conditional edge router for the correction loop.
    Returns the name of the next node to execute, or 'END' to exit the loop.
    """
    score = state.get("score", 0.0)
    iterations = state.get("iterations", 0)
    history = state.get("score_history", [])
    
    if score >= 95.0:
        return "SUCCESS"
        
    if iterations >= 5:
        return "BEST_RESULT"
        
    if len(history) >= 3:
        diff1 = history[-1] - history[-2]
        diff2 = history[-2] - history[-3]
        if diff1 < 1.0 and diff2 < 1.0:
            return "PLATEAU"
            
    return "visual_diff"
