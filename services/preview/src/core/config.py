import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PORT: int = int(os.environ.get("PORT", 8004))
    SANDBOX_BASE_DIR: str = os.environ.get("SANDBOX_BASE_DIR", "/tmp/websynth_sandboxes")
    BASE_PREVIEW_URL: str = os.environ.get("BASE_PREVIEW_URL", "http://localhost:8004")

    class Config:
        env_file = ".env"

settings = Settings()
