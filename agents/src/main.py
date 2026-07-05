from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel


app = FastAPI(title="WebSynth Agents Pipeline")

from typing import Optional

class RunRequest(BaseModel):
    job_id: str
    url: Optional[str] = None
    image_base64: Optional[str] = None
    project_id: str
    output_format: str
    vision_model: Optional[str] = None
    vision_api_key: Optional[str] = None
    codegen_model: Optional[str] = None
    codegen_api_key: Optional[str] = None

import os
import psycopg

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://websynth:websynth_pass@postgres:5432/websynth_db")
conn_str = DATABASE_URL.replace("+asyncpg", "").replace("+psycopg", "")

from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

async def execute_graph(req: RunRequest):
    # Provide the initial state for the pipeline
    initial_state = {
        "job_id": req.job_id,
        "url": req.url,
        "image_base64": req.image_base64,
        "project_id": req.project_id,
        "output_format": req.output_format,
        "vision_model": req.vision_model,
        "vision_api_key": req.vision_api_key,
        "codegen_model": req.codegen_model,
        "codegen_api_key": req.codegen_api_key,
        "crawl_result_path": None,
        "analysis_result_path": None,
        "generation_result_path": None,
        "errors": [],
        "iterations": 0,
        "score": 0.0,
        "stage": "started"
    }
    
    config = {"configurable": {"thread_id": req.job_id}}
    try:
        async with AsyncPostgresSaver.from_conn_string(conn_str) as saver:
            await saver.setup()
            
            from src.graphs.main_graph import get_compiled_graph
            graph = get_compiled_graph(saver)
            
            async for output in graph.astream(initial_state, config=config):
                pass
        final_status = "completed"
    except Exception as e:
        import traceback
        import sys
        print(f"Graph execution failed for {req.job_id}: {e}")
        traceback.print_exc()
        sys.stdout.flush()
        final_status = "failed"
    
    # Update job status in Postgres
    try:
        async with await psycopg.AsyncConnection.connect(conn_str, autocommit=True) as conn:
            async with conn.cursor() as cur:
                await cur.execute(
                    "UPDATE jobs SET status = %s WHERE id = %s",
                    (final_status, int(req.job_id))
                )
    except Exception as e:
        print(f"Failed to update job status: {e}")

@app.post("/run")
async def run_pipeline(req: RunRequest, background_tasks: BackgroundTasks):
    try:
        async with await psycopg.AsyncConnection.connect(conn_str, autocommit=True) as conn:
            async with conn.cursor() as cur:
                await cur.execute(
                    "UPDATE jobs SET status = 'running' WHERE id = %s",
                    (int(req.job_id),)
                )
    except Exception as e:
        print(f"Failed to set job running: {e}")
        
    background_tasks.add_task(execute_graph, req)
    return {"job_id": req.job_id, "status": "running"}

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8004, reload=False)
