from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from .connection_manager import manager
from .events import ProgressEvent

router = APIRouter()

@router.websocket("/jobs/{job_id}/progress")
async def websocket_endpoint(websocket: WebSocket, job_id: str):
    await manager.connect(websocket, job_id)
    try:
        while True:
            # We don't expect messages from the client in this flow
            data = await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket, job_id)

# Internal endpoint for agents to push progress updates
@router.post("/_internal/broadcast")
async def internal_broadcast(event: ProgressEvent):
    await manager.broadcast_to_job(event)
    return {"status": "broadcasted"}
