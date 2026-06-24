import asyncio
from src.state.pipeline_state import PipelineState
from src.tools.websocket_tool import WebSocketTool
import httpx
import os
from minio import Minio

async def generate_poller(state: PipelineState) -> dict:
    ws = WebSocketTool()
    
    endpoint = os.getenv("MINIO_ENDPOINT", "minio:9000")
    access_key = os.getenv("MINIO_ACCESS_KEY", "admin")
    secret_key = os.getenv("MINIO_SECRET_KEY", "admin123")
    
    client = Minio(
        endpoint,
        access_key=access_key,
        secret_key=secret_key,
        secure=False
    )
    bucket = "websynth-assets"
    object_name = f"{state['project_id']}/output/output.zip"
    
    max_retries = 30
    for i in range(max_retries):
        try:
            client.stat_object(bucket, object_name)
            await ws.broadcast_progress(state["job_id"], "GENERATE", 100, "Generation output confirmed.")
            return {"generation_result_path": object_name, "stage": "generate_completed"}
        except Exception:
            await ws.broadcast_progress(state["job_id"], "GENERATE", 50, f"Polling generation result ({i+1}/{max_retries})...")
            await asyncio.sleep(5)
            
    raise Exception("Timeout waiting for generation result")
