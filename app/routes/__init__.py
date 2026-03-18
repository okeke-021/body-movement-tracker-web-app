from fastapi import APIRouter

router = APIRouter()

from . import auth, users, movements, websocket

router.include_router(auth.router, prefix="/auth", tags=["auth"])
router.include_router(users.router, prefix="/users", tags=["users"])
router.include_router(movements.router, prefix="/movements", tags=["movements"])
router.include_router(websocket.router, prefix="/ws", tags=["websocket"])