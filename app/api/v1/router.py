"""API v1 router aggregating all v1 endpoint modules."""

from app.api.v1.endpoints import health
from fastapi import APIRouter

api_router = APIRouter()
api_router.include_router(health.router, prefix="/health", tags=["Health"])
