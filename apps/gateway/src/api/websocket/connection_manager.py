from fastapi import WebSocket
from typing import Dict, List
import json
from .events import ProgressEvent

class ConnectionManager:
    def __init__(self):
        # Maps job_id to a list of active websocket connections
        self.active_connections: Dict[str, List[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, job_id: str):
        await websocket.accept()
        if job_id not in self.active_connections:
            self.active_connections[job_id] = []
        self.active_connections[job_id].append(websocket)

    def disconnect(self, websocket: WebSocket, job_id: str):
        if job_id in self.active_connections:
            self.active_connections[job_id].remove(websocket)
            if not self.active_connections[job_id]:
                del self.active_connections[job_id]

    async def broadcast_to_job(self, event: ProgressEvent):
        job_id = event.job_id
        if job_id in self.active_connections:
            # Map ProgressEvent to the formats expected by the frontend's useWebSocket
            log_msg = json.dumps({
                "type": "log",
                "node": event.stage,
                "message": event.message,
                "level": "error" if "error" in event.message.lower() or "fail" in event.message.lower() else "info"
            })
            progress_msg = json.dumps({
                "type": "progress",
                "progress": event.progress
            })
            
            status_val = "running"
            if event.progress == 100 or "complete" in event.message.lower():
                status_val = "completed"
            elif "error" in event.message.lower() or "fail" in event.message.lower():
                status_val = "failed"
                
            status_msg = json.dumps({
                "type": "status",
                "status": status_val,
                "node": event.stage
            })

            # Iterate over a copy of the list to avoid issues if we remove connections
            for connection in list(self.active_connections[job_id]):
                try:
                    await connection.send_text(log_msg)
                    await connection.send_text(progress_msg)
                    await connection.send_text(status_msg)
                except Exception:
                    # Handle dead connections
                    self.disconnect(connection, job_id)

manager = ConnectionManager()
