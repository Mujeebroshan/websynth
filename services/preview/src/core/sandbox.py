import os
import uuid
import shutil
import asyncio
from typing import Dict, Any, Optional
from .config import settings

class SandboxManager:
    def __init__(self):
        self.base_dir = settings.SANDBOX_BASE_DIR
        os.makedirs(self.base_dir, exist_ok=True)
        self.active_sandboxes: Dict[str, Dict[str, Any]] = {}
        # Simple port allocator
        self.next_port = 10000

    async def create_sandbox(self, project_id: str, output_format: str, files: Dict[str, str]) -> str:
        sandbox_id = f"sandbox_{project_id}_{uuid.uuid4().hex[:8]}"
        sandbox_path = os.path.join(self.base_dir, sandbox_id)
        os.makedirs(sandbox_path, exist_ok=True)
        
        # Write files to sandbox
        for filepath, content in files.items():
            full_path = os.path.join(sandbox_path, filepath)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, "w", encoding="utf-8") as f:
                f.write(content)
                
        # Allocate port
        port = self.next_port
        self.next_port += 1
        
        # Start the appropriate dev server based on output format
        if output_format == "nextjs":
            # Start Next.js with Turbopack
            cmd = ["npx", "next", "dev", "--turbo", "-p", str(port)]
        else:
            # Start Vite for HTML/Vanilla
            cmd = ["npx", "vite", "--port", str(port), "--strictPort"]
            
        process = await asyncio.create_subprocess_exec(
            *cmd,
            cwd=sandbox_path,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        
        self.active_sandboxes[sandbox_id] = {
            "project_id": project_id,
            "path": sandbox_path,
            "process": process,
            "port": port,
            "format": output_format,
            "status": "running"
        }
        
        return sandbox_id
        
    def get_preview_url(self, sandbox_id: str) -> str:
        sandbox = self.active_sandboxes.get(sandbox_id)
        if not sandbox:
            return ""
        # In a real production setup, we'd route this via an Nginx reverse proxy
        # using the sandbox_id. For now, return the direct localhost port.
        return f"http://localhost:{sandbox['port']}"
        
    def get_sandbox_status(self, sandbox_id: str) -> Optional[Dict[str, Any]]:
        sandbox = self.active_sandboxes.get(sandbox_id)
        if not sandbox:
            return None
            
        process = sandbox["process"]
        if process.returncode is not None:
            sandbox["status"] = "exited"
            
        return {
            "sandbox_id": sandbox_id,
            "status": sandbox["status"],
            "port": sandbox["port"],
            "format": sandbox["format"]
        }
        
    async def stop_sandbox(self, sandbox_id: str) -> bool:
        sandbox = self.active_sandboxes.get(sandbox_id)
        if not sandbox:
            return False
            
        process = sandbox["process"]
        if process.returncode is None:
            process.terminate()
            try:
                await asyncio.wait_for(process.wait(), timeout=5.0)
            except asyncio.TimeoutError:
                process.kill()
                
        # Cleanup directory
        shutil.rmtree(sandbox["path"], ignore_errors=True)
        del self.active_sandboxes[sandbox_id]
        return True
