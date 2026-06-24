from sqlalchemy import Column, String, ForeignKey, Integer
from sqlalchemy.orm import relationship
from src.models.base import Base

class Page(Base):
    __tablename__ = "pages"
    
    project_id = Column(Integer, ForeignKey("projects.id"))
    url = Column(String, nullable=False)
    title = Column(String, nullable=True)
    
    project = relationship("Project")
