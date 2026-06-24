from langgraph.graph import StateGraph, END
from src.state.pipeline_state import PipelineState
from src.nodes.crawl_dispatcher_node import crawl_dispatcher
from src.nodes.crawl_poller_node import crawl_poller

def get_crawl_graph():
    workflow = StateGraph(PipelineState)
    
    workflow.add_node("crawl_dispatcher", crawl_dispatcher)
    workflow.add_node("crawl_poller", crawl_poller)
    
    workflow.set_entry_point("crawl_dispatcher")
    
    # Normally we might check if dispatcher failed, but we'll let main graph handle errors, 
    # or poller handle the timeout if path is missing
    workflow.add_edge("crawl_dispatcher", "crawl_poller")
    workflow.add_edge("crawl_poller", END)
    
    return workflow.compile()
