from sqlalchemy import Column, String, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship
from src.models.base import Base

class DesignToken(Base):
    __tablename__ = "design_tokens"
    
    project_id = Column(Integer, ForeignKey("projects.id"))
    token_type = Column(String, nullable=False) # e.g. color, typography
    value = Column(JSON, nullable=False)
    
    project = relationship("Project")
