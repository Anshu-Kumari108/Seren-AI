
from app.models.activity import Activity
from app.schemas.activity import ActivityCreate, ActivityResponse
from datetime import datetime, time, timedelta

from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.chat import ChatSession
from app.models.message import Message
from app.routes.auth import get_db, get_current_user
from pydantic import BaseModel

router = APIRouter()
class ActivityCompletion(BaseModel):
    completed: bool

@router.get("/today")
def get_today_activity(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    today = datetime.now().date()

    start_time = datetime.combine(today, time.min)
    end_time = start_time + timedelta(days=1)

    total_messages = (
        db.query(func.count(Message.id))
        .join(ChatSession, Message.session_id == ChatSession.id)
        .filter(
            ChatSession.user_id == current_user.id,
            Message.created_at >= start_time,
            Message.created_at < end_time
        )
        .scalar()
    )

    total_sessions = (
        db.query(func.count(ChatSession.id))
        .filter(
            ChatSession.user_id == current_user.id,
            ChatSession.created_at >= start_time,
            ChatSession.created_at < end_time
        )
        .scalar()
    )

    return {
        "date": str(today),
        "total_messages": total_messages or 0,
        "total_sessions": total_sessions or 0
    }


@router.post("/", response_model=ActivityResponse)
def create_activity(
    activity_data: ActivityCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    new_activity = Activity(
        user_id=current_user.id,
        type=activity_data.type,
        name=activity_data.name,
        description=activity_data.description,
        duration=activity_data.duration,
        difficulty=activity_data.difficulty,
        feedback=activity_data.feedback
    )

    db.add(new_activity)
    db.commit()
    db.refresh(new_activity)

    return new_activity


@router.get("/")
def get_user_activities(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    activities = (
        db.query(Activity)
        .filter(Activity.user_id == current_user.id)
        .order_by(Activity.created_at.desc())
        .all()
    )

    return activities


@router.patch("/{activity_id}/complete")
def update_activity_completion(
    activity_id: int,
    data: ActivityCompletion,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    activity = (
        db.query(Activity)
        .filter(
            Activity.id == activity_id,
            Activity.user_id == current_user.id
        )
        .first()
    )

    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")

    activity.completed = data.completed
    db.commit()
    db.refresh(activity)

    return {
        "message": "Activity status updated",
        "completed": activity.completed
    }

@router.delete("/{activity_id}")
def delete_activity(
    activity_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    activity = (
        db.query(Activity)
        .filter(
            Activity.id == activity_id,
            Activity.user_id == current_user.id
        )
        .first()
    )

    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")

    db.delete(activity)
    db.commit()

    return {"message": "Activity deleted successfully"}