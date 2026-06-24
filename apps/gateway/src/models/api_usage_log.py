from sqlalchemy import Column, String, Integer, Float
from src.models.base import Base

class ApiUsageLog(Base):
    __tablename__ = "api_usage_logs"
    
    provider = Column(String, nullable=False)
    model = Column(String, nullable=False)
    tokens_used = Column(Integer, nullable=False)
    cost = Column(Float, nullable=False, default=0.0)
