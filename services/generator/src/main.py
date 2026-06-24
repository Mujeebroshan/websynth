from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import asyncio
from src.orchestrator import GeneratorOrchestrator

app = FastAPI(title="Generator Service")
orchestrator = GeneratorOrchestrator()

class GenerateRequest(BaseModel):
    analysis_result_path: str
    project_id: str
    output_format: str
    job_id: str

class PartialGenerateRequest(BaseModel):
    component_id: str
    component_spec: Dict[str, Any]
    current_code: str
    error_classification: str
    output_format: str

async def run_generate_task_async(req: GenerateRequest):
    try:
        zip_path = await orchestrator.run(req.project_id, req.output_format)
        print(f"Generated {req.output_format} project at {zip_path}")
    except Exception as e:
        print(f"Error during generation: {e}")

def run_generate_task(req: GenerateRequest):
    asyncio.run(run_generate_task_async(req))

@app.post("/generate")
async def generate(req: GenerateRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(run_generate_task, req)
    return {"job_id": req.job_id, "status": "queued"}

@app.post("/generate/partial")
async def partial_generate(req: PartialGenerateRequest):
    # TODO: Orchestrate partial regeneration using repair_prompt.py
    return {"patched_code": ""}

@app.get("/health")
async def health():
    return {"status": "ok", "service": "generator"}
