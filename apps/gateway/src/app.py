from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.config import settings

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # For local development we can allow all
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health")
    async def health_check():
        return {"status": "ok", "environment": settings.ENVIRONMENT}

    from src.api.v1 import router as api_v1_router
    from src.api.websocket.job_progress import router as ws_router
    
    app.include_router(api_v1_router, prefix="/api/v1")
    
    # WebSocket router does not have prefix inside job_progress.py if it uses /jobs/...
    # but the internal broadcast is mapped to /_internal/broadcast which we can prefix if we want
    # wait, in job_progress.py:
    # @router.websocket("/jobs/{job_id}/progress")
    # @router.post("/_internal/broadcast")
    # So we'll prefix it with /ws for the ws endpoint, but the internal one shouldn't be under /ws.
    # Wait, the prompt says "Connect WebSocket to ws://localhost:8000/ws/jobs/{job_id}/progress".
    # And my internal post was to `f"{self.gateway_url}/api/v1/_internal/broadcast"`
    # Let me fix the internal post path in `websocket_tool.py` or here.
    # Let's prefix it with /ws for the websocket, and the internal broadcast will just be /ws/_internal/broadcast
    
    app.include_router(ws_router, prefix="/ws")

    return app
