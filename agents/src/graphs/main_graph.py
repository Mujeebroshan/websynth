from langgraph.graph import StateGraph, END
from src.state.pipeline_state import PipelineState
from src.graphs.crawl_graph import get_crawl_graph
from src.graphs.analysis_graph import get_analysis_graph
from src.graphs.generation_graph import get_generation_graph
from src.graphs.correction_graph import get_correction_graph
from src.nodes.checkpoint_node import checkpoint
from src.nodes.error_handler_node import error_handler

def route_after_crawl(state: PipelineState) -> str:
    return "error" if state.get("errors") else "analyze"

def route_after_analyze(state: PipelineState) -> str:
    return "error" if state.get("errors") else "generate"

def route_after_generate(state: PipelineState) -> str:
    return "error" if state.get("errors") else "correct"

def route_after_correct(state: PipelineState) -> str:
    return "error" if state.get("errors") else "checkpoint"

def get_compiled_graph(checkpointer=None):
    workflow = StateGraph(PipelineState)
    
    workflow.add_node("crawl", get_crawl_graph())
    workflow.add_node("analyze", get_analysis_graph())
    workflow.add_node("generate", get_generation_graph())
    workflow.add_node("correct", get_correction_graph())
    
    workflow.add_node("checkpoint", checkpoint)
    workflow.add_node("error_handler", error_handler)
    
    workflow.set_entry_point("crawl")
    
    workflow.add_conditional_edges("crawl", route_after_crawl, {"error": "error_handler", "analyze": "analyze"})
    workflow.add_conditional_edges("analyze", route_after_analyze, {"error": "error_handler", "generate": "generate"})
    workflow.add_conditional_edges("generate", route_after_generate, {"error": "error_handler", "correct": "correct"})
    workflow.add_conditional_edges("correct", route_after_correct, {"error": "error_handler", "checkpoint": "checkpoint"})
    
    workflow.add_edge("checkpoint", END)
    workflow.add_edge("error_handler", END)
    
    return workflow.compile(checkpointer=checkpointer)
