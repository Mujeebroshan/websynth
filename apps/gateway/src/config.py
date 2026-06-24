from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "WebSynth API"
    VERSION: str = "0.1.0"
    ENVIRONMENT: str = "development"
    
    # DB
    DATABASE_URL: str
    
    # Redis
    REDIS_URL: str
    
    # MinIO
    MINIO_ENDPOINT: str
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    
    # Security
    JWT_SECRET: str
    
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
