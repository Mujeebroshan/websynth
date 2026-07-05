import pytest
from services.preview.src.core.sandbox import SandboxManager

@pytest.mark.asyncio
async def test_sandbox_lifecycle():
    manager = SandboxManager()
    sandbox_id = await manager.create_sandbox("test-id", "html", {"index.html": "<h1>Test</h1>"})
    assert sandbox_id is not None
    
    status = manager.get_sandbox_status(sandbox_id)
    assert status["status"] == "running"
    
    success = await manager.stop_sandbox(sandbox_id)
    assert success is True
