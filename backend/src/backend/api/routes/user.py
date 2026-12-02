from backend.api import router
from backend.services.session import session
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/user", tags=["User"])

@router.get("/me")
async def get_current_user():
    if not session.is_authenticated:
        raise HTTPException(status_code=401)

    return session.user