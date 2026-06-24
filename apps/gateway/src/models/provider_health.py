from sqlalchemy import Column, String, Boolean, DateTime
from src.models.base import Base

class ProviderHealth(Base):
    __tablename__ = "provider_health"
    
    provider = Column(String, unique=True, index=True, nullable=False)
    is_healthy = Column(Boolean, default=True)
    last_check = Column(DateTime(timezone=True), nullable=True)
