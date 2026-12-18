"""Admin-facing API routes."""
from fastapi import APIRouter

from app.api.admin import order

router = APIRouter(tags=["admin"])
router.include_router(order.router)


@router.get("/ping")
def ping() -> dict[str, str]:
    return {"scope": "admin", "status": "ok"}
