import uvicorn
from fastapi import FastAPI

from app.routers import routers
from config import app_settings
from loguru import logger

app = FastAPI(title=app_settings.APP_NAME, version=app_settings.app_version)


app.include_router(routers.main_router)


if __name__ == '__main__':
    logger.info(f'Starting server on http://{app_settings.APP_HOST}:{app_settings.APP_PORT}/docs')
    uvicorn.run(
        'main:app',
        host=app_settings.APP_HOST,
        port=app_settings.APP_PORT,
        reload=app_settings.APP_RELOAD,
    )
