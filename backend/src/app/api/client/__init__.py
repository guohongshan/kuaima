"""Client-facing API routes."""
from fastapi import APIRouter

from app.api.client import order

router = APIRouter(tags=["client"])
router.include_router(order.router)


@router.get("/ping")
def ping() -> dict[str, str]:
    return {"scope": "client", "status": "ok"}
