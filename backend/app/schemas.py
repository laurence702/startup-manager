from typing import Optional, List
from datetime import datetime
from .models import IdeaStatus
from pydantic import BaseModel, EmailStr, ConfigDict

# User Schemas
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    
    model_config = ConfigDict(from_attributes=True)

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Idea Schemas
class IdeaBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: IdeaStatus = IdeaStatus.IDEA
    problem: Optional[str] = None
    solution: Optional[str] = None
    unique_value_prop: Optional[str] = None
    revenue_streams: Optional[str] = None

class IdeaCreate(IdeaBase):
    pass

class IdeaUpdate(IdeaBase):
    title: Optional[str] = None
    status: Optional[IdeaStatus] = None

class Idea(IdeaBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    owner_id: int

    model_config = ConfigDict(from_attributes=True)

# Milestone Schemas
class MilestoneBase(BaseModel):
    title: str
    completed: bool = False
    due_date: Optional[datetime] = None

class MilestoneCreate(MilestoneBase):
    pass

class MilestoneUpdate(MilestoneBase):
    title: Optional[str] = None
    completed: Optional[bool] = None

class Milestone(MilestoneBase):
    id: int
    idea_id: int
    model_config = ConfigDict(from_attributes=True)
