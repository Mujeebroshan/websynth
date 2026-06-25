import asyncio
from src.state.pipeline_state import PipelineState
from src.tools.minio_tool import MinioTool
from src.tools.websocket_tool import WebSocketTool

async def analyze_poller(state: PipelineState) -> dict:
    ws = WebSocketTool()
    minio = MinioTool()
    
    path = state.get("analysis_result_path")
    if not path:
        path = f"{state['project_id']}/analysis_result.json"
        
    for _ in range(30):
        if minio.object_exists(path):
            await ws.broadcast_progress(state["job_id"], "ANALYZE", 100, "AnalysisResult confirmed in MinIO.")
            return {"analysis_result_path": path, "stage": "analyze_completed"}
        await asyncio.sleep(2)
        
    pipeline_errors = state.get("pipeline_errors", []) + [{"node": "analyze_poller", "error": "Timeout waiting for AnalysisResult in MinIO"}]
    return {"pipeline_errors": pipeline_errors}
