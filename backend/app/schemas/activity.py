from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ActivityCreate(BaseModel):
    type: str
    name: str
    description: Optional[str] = None
    duration: Optional[int] = None
    difficulty: Optional[int] = None
    feedback: Optional[str] = None


class ActivityResponse(BaseModel):
    id: int
    type: str
    name: str
    description: Optional[str] = None
    duration: Optional[int] = None
    difficulty: Optional[int] = None
    feedback: Optional[str] = None
    created_at: Optional[datetime] = None
    completed: bool = False

    class Config:
        from_attributes = True