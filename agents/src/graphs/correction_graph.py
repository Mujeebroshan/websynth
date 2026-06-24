from langgraph.graph import StateGraph, END
from src.state.pipeline_state import PipelineState
from src.nodes.visual_diff_node import visual_diff
from src.nodes.error_classifier_node import error_classifier
from src.nodes.fix_router_node import fix_router
from src.nodes.apply_fix_node import apply_fix
from src.nodes.fidelity_scorer_node import fidelity_scorer
from src.nodes.loop_controller_node import loop_controller

def get_correction_graph():
    workflow = StateGraph(PipelineState)
    
    workflow.add_node("visual_diff", visual_diff)
    workflow.add_node("error_classifier", error_classifier)
    workflow.add_node("fix_router", fix_router)
    workflow.add_node("apply_fix", apply_fix)
    workflow.add_node("fidelity_scorer", fidelity_scorer)
    
    workflow.set_entry_point("visual_diff")
    
    workflow.add_edge("visual_diff", "error_classifier")
    workflow.add_edge("error_classifier", "fix_router")
    workflow.add_edge("fix_router", "apply_fix")
    workflow.add_edge("apply_fix", "fidelity_scorer")
    
    # Conditional edge from fidelity_scorer based on loop_controller
    workflow.add_conditional_edges(
        "fidelity_scorer",
        loop_controller,
        {
            "SUCCESS": END,
            "BEST_RESULT": END,
            "PLATEAU": END,
            "visual_diff": "visual_diff"
        }
    )
    
    return workflow.compile()
