from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.core.logger import logger
from app.exceptions.google_ads import GoogleAdsBaseError, KeywordValidationError
from app.schemas.keyword import (
    KeywordFilterRequest,
    KeywordIdeaItem,
    KeywordIdeaRequest,
    KeywordSearchRequest,
    KeywordSearchResponse,
)
from app.services.google_ads_service import generate_keyword_ideas
from app.services.keyword_filter_service import filter_keywords

router = APIRouter(prefix="/keywords", tags=["keywords"])


@router.post("/ideas", response_model=KeywordSearchResponse)
async def get_keyword_ideas(req: KeywordIdeaRequest) -> KeywordSearchResponse:
    if not req.seed_keywords:
        raise HTTPException(status_code=400, detail="seed_keywords must not be empty")

    try:
        items = generate_keyword_ideas(
            seed_keywords=req.seed_keywords,
            language_code=req.language_code,
            geo_target_country=req.geo_target_country,
        )
        return KeywordSearchResponse(
            success=True,
            total_ideas=len(items),
            filtered_count=len(items),
            items=items,
        )
    except GoogleAdsBaseError as exc:
        logger.error("Keyword ideas error: %s", exc.detail)
        raise HTTPException(status_code=502, detail=exc.detail) from exc


@router.post("/filter", response_model=KeywordSearchResponse)
async def filter_keyword_items(req: KeywordFilterRequest) -> KeywordSearchResponse:
    filtered = filter_keywords(
        items=req.items,
        include_words=req.include_words,
        exclude_words=req.exclude_words,
        brand_words=req.brand_words,
        min_avg_monthly_searches=req.min_avg_monthly_searches,
        allowed_competitions=req.allowed_competitions,
        recent_months_check=req.recent_months_check,
    )
    return KeywordSearchResponse(
        success=True,
        total_ideas=len(req.items),
        filtered_count=len(filtered),
        items=filtered,
    )


@router.post("/search", response_model=KeywordSearchResponse)
async def search_keywords(req: KeywordSearchRequest) -> KeywordSearchResponse:
    if not req.seed_keywords:
        raise HTTPException(status_code=400, detail="seed_keywords must not be empty")

    try:
        ideas = generate_keyword_ideas(
            seed_keywords=req.seed_keywords,
            language_code=req.language_code,
            geo_target_country=req.geo_target_country,
        )
    except GoogleAdsBaseError as exc:
        logger.error("Search — keyword ideas error: %s", exc.detail)
        raise HTTPException(status_code=502, detail=exc.detail) from exc

    filtered = filter_keywords(
        items=ideas,
        include_words=req.include_words,
        exclude_words=req.exclude_words,
        brand_words=req.brand_words,
        min_avg_monthly_searches=req.min_avg_monthly_searches,
        allowed_competitions=req.allowed_competitions,
        recent_months_check=req.recent_months_check,
    )

    return KeywordSearchResponse(
        success=True,
        total_ideas=len(ideas),
        filtered_count=len(filtered),
        items=filtered,
    )
