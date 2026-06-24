import asyncio
import websockets
import json
import sys

async def test_ws(job_id):
    try:
        async with websockets.connect(f"ws://localhost:8000/ws/jobs/{job_id}/progress") as ws:
            print(f"Connected to WebSocket for job {job_id}")
            for _ in range(10):
                try:
                    msg = await asyncio.wait_for(ws.recv(), timeout=60.0)
                    print("RECEIVED:", msg)
                except asyncio.TimeoutError:
                    print("Timeout waiting for message")
                    break
    except Exception as e:
        print("WebSocket connection failed:", e)

if __name__ == "__main__":
    job_id = sys.argv[1] if len(sys.argv) > 1 else "1"
    asyncio.run(test_ws(job_id))
