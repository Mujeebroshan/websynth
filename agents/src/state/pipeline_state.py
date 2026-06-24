from typing import TypedDict, List, Optional, Any

class PipelineState(TypedDict):
    job_id: str
    url: str
    project_id: str
    output_format: str
    
    crawl_result_path: Optional[str]
    analysis_result_path: Optional[str]
    generation_result_path: Optional[str]
    
    errors: List[dict]
    iterations: int
    score: float
    score_history: List[float]
    stage: str
