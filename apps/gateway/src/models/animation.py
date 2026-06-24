from sqlalchemy import Column, String, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship
from src.models.base import Base

class Animation(Base):
    __tablename__ = "animations"
    
    component_id = Column(Integer, ForeignKey("components.id"))
    tier = Column(String, nullable=False) # e.g. Tier 1, 2, 3
    details = Column(JSON, nullable=True)
    
    component = relationship("Component")
