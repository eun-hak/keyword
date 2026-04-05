from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field

from app.utils.enums import CompetitionLevel


class KeywordMonthlySearch(BaseModel):
    year: int
    month: int
    searches: int


class KeywordIdeaItem(BaseModel):
    keyword: str
    avg_monthly_searches: int = 0
    competition: str = CompetitionLevel.UNSPECIFIED.value
    competition_index: Optional[int] = None
    monthly_searches: list[KeywordMonthlySearch] = Field(default_factory=list)


class KeywordIdeaRequest(BaseModel):
    seed_keywords: list[str] = Field(..., min_length=1, max_length=20)
    language_code: str = "ko"
    geo_target_country: str = "KR"


class KeywordFilterRequest(BaseModel):
    items: list[KeywordIdeaItem]
    include_words: list[str] = Field(default_factory=list)
    exclude_words: list[str] = Field(default_factory=list)
    brand_words: list[str] = Field(default_factory=list)
    min_avg_monthly_searches: int = 100
    allowed_competitions: list[str] = Field(
        default_factory=lambda: [CompetitionLevel.LOW.value, CompetitionLevel.MEDIUM.value]
    )
    recent_months_check: int = 3


class KeywordSearchRequest(BaseModel):
    seed_keywords: list[str] = Field(..., min_length=1, max_length=20)
    language_code: str = "ko"
    geo_target_country: str = "KR"
    include_words: list[str] = Field(default_factory=list)
    exclude_words: list[str] = Field(default_factory=list)
    brand_words: list[str] = Field(default_factory=list)
    min_avg_monthly_searches: int = 100
    allowed_competitions: list[str] = Field(
        default_factory=lambda: [CompetitionLevel.LOW.value, CompetitionLevel.MEDIUM.value]
    )
    recent_months_check: int = 3


class KeywordSearchResponse(BaseModel):
    success: bool
    total_ideas: int = 0
    filtered_count: int = 0
    items: list[KeywordIdeaItem] = Field(default_factory=list)
