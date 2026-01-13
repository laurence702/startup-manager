from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Text, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from .database import Base

class IdeaStatus(str, enum.Enum):
    IDEA = "idea"
    VALIDATION = "validation"
    MVP = "mvp"
    COMPLETED = "completed"
    ABANDONED = "abandoned"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)

    ideas = relationship("Idea", back_populates="owner")

class Milestone(Base):
    __tablename__ = "milestones"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(Boolean, default=False)
    due_date = Column(DateTime(timezone=True), nullable=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"))

    idea = relationship("Idea", back_populates="milestones")

class Idea(Base):
    __tablename__ = "ideas"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text, nullable=True)
    status = Column(Enum(IdeaStatus), default=IdeaStatus.IDEA)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    owner_id = Column(Integer, ForeignKey("users.id"))
    
    problem = Column(Text, nullable=True)
    solution = Column(Text, nullable=True)
    unique_value_prop = Column(Text, nullable=True)
    revenue_streams = Column(Text, nullable=True)

    owner = relationship("User", back_populates="ideas")
    milestones = relationship("Milestone", back_populates="idea", cascade="all, delete-orphan")
