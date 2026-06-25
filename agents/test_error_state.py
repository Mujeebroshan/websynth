import asyncio
import os
from src.state.pipeline_state import PipelineState
from src.nodes.error_classifier_node import error_classifier

async def test_error_separation():
    print("Testing Error Classifier Node...")
    
    state: PipelineState = {
        "job_id": "test_job",
        "project_id": "test_project",
        "url": "https://example.com",
        "pipeline_errors": [{"node": "crawl_poller", "error": "Timeout"}],
        "visual_findings": [{"node": "visual_diff", "type": "visual", "message": "difference in color"}],
        "iterations": 0,
        "score": 0.0,
        "score_history": [],
        "stage": "visual_diff_completed"
    }
    
    try:
        updates = await error_classifier(state)
        print("Updates from error_classifier:")
        print(updates)
    except Exception as e:
        print(f"Error during error_classifier: {e}")

if __name__ == "__main__":
    asyncio.run(test_error_separation())
