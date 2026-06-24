from sqlalchemy import Column, String, ForeignKey, Integer, JSON
from sqlalchemy.orm import relationship
from src.models.base import Base

class Component(Base):
    __tablename__ = "components"
    
    page_id = Column(Integer, ForeignKey("pages.id"))
    name = Column(String, nullable=False)
    props = Column(JSON, nullable=True)
    
    page = relationship("Page")
