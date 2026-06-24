from langgraph.graph import StateGraph, END
from src.state.pipeline_state import PipelineState
from src.nodes.analyze_dispatcher_node import analyze_dispatcher
from src.nodes.analyze_poller_node import analyze_poller

def get_analysis_graph():
    workflow = StateGraph(PipelineState)
    
    workflow.add_node("analyze_dispatcher", analyze_dispatcher)
    workflow.add_node("analyze_poller", analyze_poller)
    
    workflow.set_entry_point("analyze_dispatcher")
    workflow.add_edge("analyze_dispatcher", "analyze_poller")
    workflow.add_edge("analyze_poller", END)
    
    return workflow.compile()
