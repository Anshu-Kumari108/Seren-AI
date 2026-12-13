from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from app.models.message import Message
from app.database import SessionLocal
from app.models.chat import ChatSession
from app.schemas.chat import ChatSessionCreate, ChatSessionResponse
from app.routes.auth import get_db, get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/sessions", response_model=ChatSessionResponse)
def create_chat_session(
    chat: ChatSessionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_chat = ChatSession(
        user_id=current_user.id,
        title=chat.title
    )

    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)

    return new_chat


@router.get("/sessions", response_model=list[ChatSessionResponse])
def get_chat_sessions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sessions = db.query(ChatSession).filter(
        ChatSession.user_id == current_user.id
    ).order_by(ChatSession.updated_at.desc()).all()

    return sessions



@router.delete("/sessions/{session_id}")
def delete_chat_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    chat_session = db.query(ChatSession).filter(
        ChatSession.id == session_id,
        ChatSession.user_id == current_user.id
    ).first()

    if not chat_session:
        raise HTTPException(
            status_code=404,
            detail="Chat session not found"
        )

    db.query(Message).filter(
        Message.session_id == session_id
    ).delete(synchronize_session=False)

    db.delete(chat_session)
    db.commit()

    return {"message": "Chat session deleted successfully"}
