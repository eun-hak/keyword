from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import google_ads, health, keywords
from app.core.config import get_settings
from app.core.logger import logger


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title="Keyword Automation Tool",
        description="Google Ads 기반 키워드 자동화 내부 도구",
        version="0.1.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.frontend_origin],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router)
    app.include_router(google_ads.router)
    app.include_router(keywords.router)

    logger.info(
        "App started - env=%s, frontend_origin=%s",
        settings.app_env,
        settings.frontend_origin,
    )

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    settings = get_settings()
    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.app_env == "local",
    )
