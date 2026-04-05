from __future__ import annotations

from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException

from app.core.config import get_settings
from app.core.logger import logger
from app.exceptions.google_ads import GoogleAdsAuthError, GoogleAdsRequestError
from app.schemas.keyword import KeywordIdeaItem, KeywordMonthlySearch
from app.services.google_ads_client import build_google_ads_client
from app.utils.enums import GEO_TARGET_CONSTANTS, LANGUAGE_CONSTANTS


def test_connection() -> dict[str, str | bool]:
    """레벨 1+2 연결 테스트: 클라이언트 생성 → 실제 accessible customer 조회."""
    settings = get_settings()
    client = build_google_ads_client(settings)
    customer_id = settings.google_ads_customer_id

    logger.info("Testing Google Ads connection for customer_id=%s", customer_id)

    try:
        ga_service = client.get_service("GoogleAdsService")
        query = "SELECT customer.id, customer.descriptive_name FROM customer LIMIT 1"
        response = ga_service.search(customer_id=customer_id, query=query)

        for row in response:
            logger.info(
                "Connection OK - customer %s (%s)",
                row.customer.id,
                row.customer.descriptive_name,
            )
            return {
                "success": True,
                "message": "Google Ads API connection successful",
                "customer_id": str(row.customer.id),
            }

        return {
            "success": True,
            "message": "Google Ads API connection successful (no rows)",
            "customer_id": customer_id,
        }

    except GoogleAdsException as exc:
        error_messages = [
            e.message for e in exc.failure.errors
        ] if exc.failure else [str(exc)]
        detail = "; ".join(error_messages)
        logger.error("Google Ads connection test failed: %s", detail)
        raise GoogleAdsAuthError(
            message="Google Ads API connection failed",
            detail=detail,
        ) from exc
    except Exception as exc:
        logger.error("Unexpected error during connection test: %s", exc)
        raise GoogleAdsRequestError(
            message="Google Ads API connection failed",
            detail=str(exc),
        ) from exc


def generate_keyword_ideas(
    seed_keywords: list[str],
    language_code: str = "ko",
    geo_target_country: str = "KR",
) -> list[KeywordIdeaItem]:
    settings = get_settings()
    client = build_google_ads_client(settings)
    customer_id = settings.google_ads_customer_id

    keyword_plan_idea_service = client.get_service("KeywordPlanIdeaService")

    geo_id = GEO_TARGET_CONSTANTS.get(geo_target_country)
    lang_id = LANGUAGE_CONSTANTS.get(language_code)

    if not geo_id:
        raise GoogleAdsRequestError(
            message=f"Unsupported geo_target_country: {geo_target_country}",
        )
    if not lang_id:
        raise GoogleAdsRequestError(
            message=f"Unsupported language_code: {language_code}",
        )

    geo_target = f"geoTargetConstants/{geo_id}"
    language = f"languageConstants/{lang_id}"

    logger.info(
        "Generating keyword ideas - seeds=%s, lang=%s, geo=%s",
        seed_keywords,
        language_code,
        geo_target_country,
    )

    try:
        request = client.get_type("GenerateKeywordIdeasRequest")
        request.customer_id = customer_id
        request.language = language
        request.geo_target_constants.append(geo_target)
        request.keyword_plan_network = client.enums.KeywordPlanNetworkEnum.GOOGLE_SEARCH
        request.keyword_seed.keywords.extend(seed_keywords)

        response = keyword_plan_idea_service.generate_keyword_ideas(request=request)

    except GoogleAdsException as exc:
        error_messages = [
            e.message for e in exc.failure.errors
        ] if exc.failure else [str(exc)]
        detail = "; ".join(error_messages)
        logger.error("Keyword ideas request failed: %s", detail)
        raise GoogleAdsRequestError(
            message="Failed to fetch keyword ideas",
            detail=detail,
        ) from exc
    except Exception as exc:
        logger.error("Unexpected error fetching keyword ideas: %s", exc)
        raise GoogleAdsRequestError(
            message="Failed to fetch keyword ideas",
            detail=str(exc),
        ) from exc

    items: list[KeywordIdeaItem] = []

    for idea in response:
        metrics = idea.keyword_idea_metrics

        monthly_searches: list[KeywordMonthlySearch] = []
        if metrics.monthly_search_volumes:
            for mv in metrics.monthly_search_volumes:
                monthly_searches.append(
                    KeywordMonthlySearch(
                        year=mv.year,
                        month=mv.month,
                        searches=mv.monthly_searches,
                    )
                )

        competition_name = _competition_enum_to_str(metrics.competition)

        items.append(
            KeywordIdeaItem(
                keyword=idea.text,
                avg_monthly_searches=metrics.avg_monthly_searches or 0,
                competition=competition_name,
                competition_index=(
                    metrics.competition_index
                    if metrics.competition_index is not None
                    else None
                ),
                monthly_searches=monthly_searches,
            )
        )

    logger.info("Received %d keyword ideas", len(items))
    return items


def _competition_enum_to_str(competition_enum: int) -> str:
    mapping = {
        0: "UNSPECIFIED",
        1: "UNKNOWN",
        2: "LOW",
        3: "MEDIUM",
        4: "HIGH",
    }
    return mapping.get(competition_enum, "UNSPECIFIED")
