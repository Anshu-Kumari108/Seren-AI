from fastapi import FastAPI
from app.routes import health,auth
from app.database import Base, engine
from app.models.user import User
from app.models.chat import ChatSession
from app.models.message import Message
from app.routes import chat
from app.routes import message
from fastapi.middleware.cors import CORSMiddleware
from app.routes import activity
from app.models.mood import Mood
from app.routes import mood
from app.models.activity import Activity

app = FastAPI(title="Seren AI Backend")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
Base.metadata.create_all(bind=engine)

app.include_router(health.router)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])

app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])

app.include_router(
    message.router,
    prefix="/api/messages",
    tags=["Messages"]
)

app.include_router(
    activity.router,
    prefix="/api/activity",
    tags=["Activity"]
)

app.include_router(
    mood.router,
    prefix="/api/mood",
    tags=["Mood"]
)