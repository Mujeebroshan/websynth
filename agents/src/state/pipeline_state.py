from typing import TypedDict, List, Optional, Any
try:
    from typing import NotRequired
except ImportError:
    from typing_extensions import NotRequired

class PipelineState(TypedDict, total=False):
    job_id: str
    url: str
    project_id: str
    output_format: str
    
    crawl_result_path: Optional[str]
    analysis_result_path: Optional[str]
    generation_result_path: Optional[str]
    
    original_screenshot: Optional[str]
    generated_screenshot: Optional[str]
    target_framework: Optional[str]
    generated_code: Optional[str]
    
    pipeline_errors: List[dict]
    visual_findings: List[dict]
    iterations: int
    score: float
    score_history: List[float]
    stage: str
