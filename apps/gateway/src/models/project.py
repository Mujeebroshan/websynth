from sqlalchemy import Column, String, ForeignKey, Integer
from sqlalchemy.orm import relationship
from src.models.base import Base

class Project(Base):
    __tablename__ = "projects"
    
    name = Column(String, index=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    user = relationship("User")
