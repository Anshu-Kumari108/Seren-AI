from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text,Boolean
from sqlalchemy.sql import func
from app.database import Base


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    type = Column(String(100), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    duration = Column(Integer, nullable=True)
    difficulty = Column(Integer, nullable=True)
    feedback = Column(Text, nullable=True)

    completed = Column(Boolean, default=False, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    