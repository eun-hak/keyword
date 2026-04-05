from __future__ import annotations

from google.ads.googleads.client import GoogleAdsClient

from app.core.config import Settings, get_settings
from app.core.logger import logger
from app.exceptions.google_ads import GoogleAdsAuthError, InvalidConfigError


def build_google_ads_client(settings: Settings | None = None) -> GoogleAdsClient:
    settings = settings or get_settings()

    if not settings.google_ads_developer_token:
        raise InvalidConfigError("GOOGLE_ADS_DEVELOPER_TOKEN is missing")
    if not settings.google_ads_client_id:
        raise InvalidConfigError("GOOGLE_ADS_CLIENT_ID is missing")
    if not settings.google_ads_refresh_token:
        raise InvalidConfigError("GOOGLE_ADS_REFRESH_TOKEN is missing")

    credentials: dict[str, str | bool] = {
        "developer_token": settings.google_ads_developer_token,
        "client_id": settings.google_ads_client_id,
        "client_secret": settings.google_ads_client_secret,
        "refresh_token": settings.google_ads_refresh_token,
        "use_proto_plus": settings.google_ads_use_proto_plus,
    }

    if settings.google_ads_login_customer_id:
        credentials["login_customer_id"] = settings.google_ads_login_customer_id

    logger.info(
        "Building GoogleAdsClient (developer_token=%s, customer_id=%s)",
        settings.mask(settings.google_ads_developer_token),
        settings.google_ads_customer_id,
    )

    try:
        client = GoogleAdsClient.load_from_dict(credentials)
    except Exception as exc:
        raise GoogleAdsAuthError(
            message="Failed to create GoogleAdsClient",
            detail=str(exc),
        ) from exc

    return client
