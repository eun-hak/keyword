from __future__ import annotations

from fastapi import APIRouter

from app.core.logger import logger
from app.exceptions.google_ads import GoogleAdsAuthError, GoogleAdsBaseError
from app.schemas.google_ads import GoogleAdsTestResponse
from app.services.google_ads_service import test_connection

router = APIRouter(prefix="/google-ads", tags=["google-ads"])


@router.get("/test", response_model=GoogleAdsTestResponse)
async def google_ads_test() -> GoogleAdsTestResponse:
    try:
        result = test_connection()
        return GoogleAdsTestResponse(**result)
    except GoogleAdsAuthError as exc:
        logger.warning("Auth error: %s", exc.detail)
        return GoogleAdsTestResponse(
            success=False,
            message=exc.message,
            detail=exc.detail,
        )
    except GoogleAdsBaseError as exc:
        logger.error("Google Ads error: %s", exc.detail)
        return GoogleAdsTestResponse(
            success=False,
            message=exc.message,
            detail=exc.detail,
        )
    except Exception as exc:
        logger.exception("Unexpected error in google_ads_test")
        return GoogleAdsTestResponse(
            success=False,
            message="Unexpected error",
            detail=str(exc),
        )
