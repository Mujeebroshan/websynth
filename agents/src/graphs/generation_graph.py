from langgraph.graph import StateGraph, END
from src.state.pipeline_state import PipelineState
from src.nodes.generate_dispatcher_node import generate_dispatcher
from src.nodes.generate_poller_node import generate_poller

def get_generation_graph():
    workflow = StateGraph(PipelineState)
    
    workflow.add_node("generate_dispatcher", generate_dispatcher)
    workflow.add_node("generate_poller", generate_poller)
    
    workflow.set_entry_point("generate_dispatcher")
    workflow.add_edge("generate_dispatcher", "generate_poller")
    workflow.add_edge("generate_poller", END)
    
    return workflow.compile()
