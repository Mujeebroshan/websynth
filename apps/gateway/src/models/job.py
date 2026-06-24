from sqlalchemy import Column, String, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship
from src.models.base import Base

class Job(Base):
    __tablename__ = "jobs"
    
    project_id = Column(Integer, ForeignKey("projects.id"))
    status = Column(String, nullable=False, default="pending")
    result_data = Column(JSON, nullable=True)
    
    project = relationship("Project")
