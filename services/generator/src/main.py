from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
import asyncio
from src.orchestrator import GeneratorOrchestrator
from src.clients.llm_client import LLMClient
from src.prompts.repair_prompt import REPAIR_SYSTEM_PROMPT

app = FastAPI(title="Generator Service")

class PartialGenerateRequest(BaseModel):
    project_id: str
    code: str
    errors: list
    framework: str
    model: Optional[str] = None
    api_key: Optional[str] = None

class GenerateRequest(BaseModel):
    analysis_result_path: str
    project_id: str
    output_format: str
    job_id: str
    model: Optional[str] = None
    api_key: Optional[str] = None

async def run_generate_task_async(req: GenerateRequest):
    try:
        orchestrator = GeneratorOrchestrator(model=req.model, api_key=req.api_key)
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
    llm = LLMClient(model=req.model, api_key=req.api_key)
    
    error_class = "general"
    for e in req.errors:
        if e.get("type") == "classification":
            error_class = e.get("category", "general")
            break
            
    error_str = ", ".join([e.get("message", e.get("error", "unknown error")) for e in req.errors])
    
    user_prompt = f"""
Format: {req.framework}
Errors to fix: {error_str}
Error Class: {error_class}

Current Code:
{req.code}

Generate the fully repaired code based on these errors.
"""
    patched_code = await llm.generate_completion(REPAIR_SYSTEM_PROMPT, user_prompt, temperature=0.1)
    
    return {"patched_code": patched_code}

@app.get("/health")
async def health():
    return {"status": "ok", "service": "generator"}
