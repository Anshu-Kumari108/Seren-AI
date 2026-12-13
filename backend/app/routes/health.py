
from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def home():
    return {"message": "Welcome to Seren AI Backend"}


@router.get("/health")
def health_check():
    return {"status": "running"}
