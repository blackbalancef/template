from fastapi import APIRouter

from app.routers import health
from app.routers import users

main_router = APIRouter()

main_router.include_router(health.router)
main_router.include_router(users.router)
