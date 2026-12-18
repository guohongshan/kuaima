"""Aggregate API routers."""
from fastapi import APIRouter

from app.api import admin, client, health

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(client.router, prefix="/api/client")
api_router.include_router(admin.router, prefix="/api/admin")
