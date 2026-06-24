import os
import httpx

class WebSocketTool:
    def __init__(self):
        # We will use HTTP POST or Redis pubsub to tell the gateway to broadcast.
        # Since Gateway handles WS and they share Redis, a common pattern is Redis pubsub.
        # But if we want to just POST an event to an internal Gateway webhook:
        # For simplicity, let's just make a POST call to a hidden gateway endpoint that broadcasts it.
        # Or even simpler, connect to Redis and publish directly. Let's use httpx for an internal broadcast API.
        self.gateway_url = os.getenv("GATEWAY_URL", "http://gateway:8000")
        
    async def broadcast_progress(self, job_id: str, stage: str, progress: int, message: str):
        payload = {
            "job_id": job_id,
            "stage": stage,
            "progress": progress,
            "message": message
        }
        async with httpx.AsyncClient() as client:
            try:
                # Gateway should expose an internal endpoint to receive broadcasts
                await client.post(f"{self.gateway_url}/ws/_internal/broadcast", json=payload)
            except Exception as e:
                print(f"Failed to broadcast progress: {e}")
