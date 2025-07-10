from fastapi import APIRouter
from sqlalchemy import text

from app.core.db import SessionDependency

router = APIRouter(prefix='/health', tags=['health'])


@router.get('/health/ready')
async def health_ready():
    return {'status': 'ok'}


@router.get('/health/live')
async def health_live(session: SessionDependency):
    await session.execute(text('SELECT 1'))
    return {'status': 'ok'}
