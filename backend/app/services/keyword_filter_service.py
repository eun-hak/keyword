from __future__ import annotations

from app.core.logger import logger
from app.schemas.keyword import KeywordIdeaItem


def passes_include_filter(keyword: str, include_words: list[str]) -> bool:
    if not include_words:
        return True
    kw = keyword.strip().lower()
    return any(w.strip().lower() in kw for w in include_words)


def passes_exclude_filter(keyword: str, exclude_words: list[str]) -> bool:
    if not exclude_words:
        return True
    kw = keyword.strip().lower()
    return not any(w.strip().lower() in kw for w in exclude_words)


def passes_brand_filter(keyword: str, brand_words: list[str]) -> bool:
    if not brand_words:
        return True
    kw = keyword.strip().lower()
    return not any(b.strip().lower() in kw for b in brand_words)


def passes_search_volume_filter(avg_monthly_searches: int, min_volume: int) -> bool:
    return avg_monthly_searches >= min_volume


def passes_competition_filter(competition: str, allowed: list[str]) -> bool:
    if not allowed:
        return True
    return competition.upper() in [a.upper() for a in allowed]


def passes_recent_activity_filter(
    item: KeywordIdeaItem,
    recent_months: int = 3,
) -> bool:
    if not item.monthly_searches:
        return False
    sorted_months = sorted(
        item.monthly_searches,
        key=lambda m: (m.year, m.month),
        reverse=True,
    )
    recent = sorted_months[:recent_months]
    if not recent:
        return False
    return any(m.searches > 0 for m in recent)


def filter_keywords(
    items: list[KeywordIdeaItem],
    include_words: list[str] | None = None,
    exclude_words: list[str] | None = None,
    brand_words: list[str] | None = None,
    min_avg_monthly_searches: int = 100,
    allowed_competitions: list[str] | None = None,
    recent_months_check: int = 3,
) -> list[KeywordIdeaItem]:
    include_words = include_words or []
    exclude_words = exclude_words or []
    brand_words = brand_words or []
    allowed_competitions = allowed_competitions or ["LOW", "MEDIUM"]

    logger.info("Filtering %d keywords", len(items))

    result: list[KeywordIdeaItem] = []

    for item in items:
        kw = item.keyword

        if not passes_include_filter(kw, include_words):
            continue
        if not passes_exclude_filter(kw, exclude_words):
            continue
        if not passes_brand_filter(kw, brand_words):
            continue
        if not passes_search_volume_filter(item.avg_monthly_searches, min_avg_monthly_searches):
            continue
        if not passes_competition_filter(item.competition, allowed_competitions):
            continue
        if not passes_recent_activity_filter(item, recent_months_check):
            continue

        result.append(item)

    logger.info("Filtered result: %d / %d keywords passed", len(result), len(items))
    return result
