from app.services.gemini import generate_ai_response
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.message import Message
from app.models.chat import ChatSession
from app.models.user import User
from app.schemas.message import MessageCreate, MessageResponse
from app.routes.auth import get_db, get_current_user

router = APIRouter()


@router.post("/", response_model=MessageResponse)
def create_message(
    message: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    chat_session = db.query(ChatSession).filter(
        ChatSession.id == message.session_id,
        ChatSession.user_id == current_user.id
    ).first()

    if not chat_session:
        raise HTTPException(
            status_code=404,
            detail="Chat session not found"
        )

    new_message = Message(
        session_id=message.session_id,
        sender="user",
        content=message.content
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    return new_message



@router.get("/{session_id}", response_model=list[MessageResponse])
def get_messages(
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

    messages = db.query(Message).filter(
        Message.session_id == session_id
    ).order_by(Message.created_at.asc(), Message.id.asc()).all()

    return messages



@router.post("/chat")
def chat_with_ai(
    message: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Debug: Check received IDs
    print("SESSION ID RECEIVED:", message.session_id)
    print("CURRENT USER ID:", current_user.id)

    # Find the chat session
    chat_session = db.query(ChatSession).filter(
        ChatSession.id == message.session_id,
        ChatSession.user_id == current_user.id
    ).first()

    print("SESSION FOUND:", chat_session)

    if not chat_session:
        raise HTTPException(
            status_code=404,
            detail="Chat session not found"
        )

    # Save user message
    user_message = Message(
        session_id=message.session_id,
        sender="user",
        content=message.content
    )

    db.add(user_message)
    db.commit()
    db.refresh(user_message)

    # Retrieve conversation history
    chat_history = db.query(Message).filter(
        Message.session_id == message.session_id
    ).order_by(Message.id.asc()).all()

    print("CHAT HISTORY:")
    for msg in chat_history:
        print(msg.sender, ":", msg.content)

    # Generate AI response
    try:
        ai_response = generate_ai_response(
            message.content,
            chat_history
        )

    except Exception as error:
        print("AI GENERATION ERROR:", error)
        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable. Please try again later."
        )

    # Save assistant response
    assistant_message = Message(
        session_id=message.session_id,
        sender="assistant",
        content=ai_response
    )

    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)

    print("AI RESPONSE SAVED:", assistant_message.content)

    return {
        "user_message": user_message.content,
        "ai_response": assistant_message.content
    }


@router.post("/retry/{session_id}")
def retry_ai_response(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Verify that the chat session belongs to the logged-in user
    chat_session = db.query(ChatSession).filter(
        ChatSession.id == session_id,
        ChatSession.user_id == current_user.id
    ).first()

    if not chat_session:
        raise HTTPException(
            status_code=404,
            detail="Chat session not found"
        )

    # Get the latest message
    latest_message = db.query(Message).filter(
        Message.session_id == session_id
    ).order_by(Message.id.desc()).first()

    # Retry is allowed only when the latest message is unanswered
    if not latest_message or latest_message.sender != "user":
        raise HTTPException(
            status_code=400,
            detail="No unanswered user message available for retry"
        )

    # Retrieve conversation history
    chat_history = db.query(Message).filter(
        Message.session_id == session_id
    ).order_by(Message.id.asc()).all()

    try:
        ai_response = generate_ai_response(
            latest_message.content,
            chat_history
        )
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable. Please try again."
        )

    # Save the assistant response
    assistant_message = Message(
        session_id=session_id,
        sender="assistant",
        content=ai_response
    )

    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)

    return {
        "ai_response": assistant_message.content
    }
