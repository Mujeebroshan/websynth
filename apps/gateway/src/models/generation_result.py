from sqlalchemy import Column, String, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship
from src.models.base import Base

class GenerationResult(Base):
    __tablename__ = "generation_results"
    
    job_id = Column(Integer, ForeignKey("jobs.id"))
    output_format = Column(String, nullable=False) # nextjs or html
    archive_url = Column(String, nullable=True)
    
    job = relationship("Job")
