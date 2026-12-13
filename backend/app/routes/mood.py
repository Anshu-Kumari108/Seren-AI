
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from sqlalchemy import func
from datetime import datetime, time

from app.database import SessionLocal
from app.models.mood import Mood
from app.routes.auth import get_db, get_current_user
from pydantic import BaseModel

router = APIRouter()
class MoodCreate(BaseModel):
  score: int
  note: Optional[str] = None

# Save a mood entry
@router.post("/")
def save_mood(
    payload: MoodCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if payload.score < 0 or payload.score > 100:
        raise HTTPException(
            status_code=400,
            detail="Mood score must be between 0 and 100"
        )

    mood = Mood(
        user_id=current_user.id,
        score=payload.score,
        note=payload.note
    )

    db.add(mood)
    db.commit()
    db.refresh(mood)

    return {
        "message": "Mood saved successfully",
        "id": mood.id,
        "score": mood.score,
        "note": mood.note,
        "created_at": mood.created_at
    }


# Retrieve mood history for the logged-in user
@router.get("/")
def get_mood_history(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    moods = (
        db.query(Mood)
        .filter(Mood.user_id == current_user.id)
        .order_by(Mood.created_at.desc())
        .all()
    )

    return [
        {
            "id": mood.id,
            "score": mood.score,
            "note": mood.note,
            "created_at": mood.created_at
        }
        for mood in moods
    ]


@router.get("/average")
def get_average_mood(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    moods = (
        db.query(Mood)
        .filter(Mood.user_id == current_user.id)
        .all()
    )

    if not moods:
        return {"average_mood": None}

    average = round(
        sum(mood.score for mood in moods) / len(moods)
    )

    return {"average_mood": average}