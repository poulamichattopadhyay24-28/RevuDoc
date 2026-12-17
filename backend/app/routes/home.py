
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def home():
    return {
        "message": "Welcome to RevuDoc!",
        "status": "Backend is running"
    }
