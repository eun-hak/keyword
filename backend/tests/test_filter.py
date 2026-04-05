"""keyword_filter_service 단위 테스트 골격."""
import pytest

from app.schemas.keyword import KeywordIdeaItem, KeywordMonthlySearch
from app.services.keyword_filter_service import (
    filter_keywords,
    passes_brand_filter,
    passes_competition_filter,
    passes_exclude_filter,
    passes_include_filter,
    passes_recent_activity_filter,
    passes_search_volume_filter,
)


def _make_item(
    keyword: str = "테스트 키워드",
    avg: int = 500,
    comp: str = "LOW",
    monthly: list[tuple[int, int, int]] | None = None,
) -> KeywordIdeaItem:
    ms = []
    if monthly:
        ms = [KeywordMonthlySearch(year=y, month=m, searches=s) for y, m, s in monthly]
    else:
        ms = [
            KeywordMonthlySearch(year=2025, month=10, searches=100),
            KeywordMonthlySearch(year=2025, month=11, searches=120),
            KeywordMonthlySearch(year=2025, month=12, searches=140),
        ]
    return KeywordIdeaItem(
        keyword=keyword,
        avg_monthly_searches=avg,
        competition=comp,
        monthly_searches=ms,
    )


class TestIncludeFilter:
    def test_empty_include_passes(self) -> None:
        assert passes_include_filter("비트코인 방법", []) is True

    def test_matching_word_passes(self) -> None:
        assert passes_include_filter("비트코인 방법", ["방법"]) is True

    def test_no_match_fails(self) -> None:
        assert passes_include_filter("비트코인 투자", ["방법", "수수료"]) is False


class TestExcludeFilter:
    def test_empty_exclude_passes(self) -> None:
        assert passes_exclude_filter("비트코인 뉴스", []) is True

    def test_matching_word_fails(self) -> None:
        assert passes_exclude_filter("비트코인 뉴스", ["뉴스"]) is False

    def test_no_match_passes(self) -> None:
        assert passes_exclude_filter("비트코인 방법", ["뉴스", "실시간"]) is True


class TestBrandFilter:
    def test_brand_detected_fails(self) -> None:
        assert passes_brand_filter("업비트 수수료", ["업비트", "빗썸"]) is False

    def test_no_brand_passes(self) -> None:
        assert passes_brand_filter("비트코인 수수료", ["업비트"]) is True


class TestSearchVolumeFilter:
    def test_above_threshold(self) -> None:
        assert passes_search_volume_filter(500, 100) is True

    def test_below_threshold(self) -> None:
        assert passes_search_volume_filter(50, 100) is False

    def test_exact_threshold(self) -> None:
        assert passes_search_volume_filter(100, 100) is True


class TestCompetitionFilter:
    def test_allowed(self) -> None:
        assert passes_competition_filter("LOW", ["LOW", "MEDIUM"]) is True

    def test_not_allowed(self) -> None:
        assert passes_competition_filter("HIGH", ["LOW", "MEDIUM"]) is False


class TestRecentActivityFilter:
    def test_active_passes(self) -> None:
        item = _make_item()
        assert passes_recent_activity_filter(item) is True

    def test_all_zero_fails(self) -> None:
        item = _make_item(
            monthly=[
                (2025, 10, 0),
                (2025, 11, 0),
                (2025, 12, 0),
            ],
        )
        assert passes_recent_activity_filter(item) is False

    def test_no_monthly_data_fails(self) -> None:
        item = _make_item(monthly=[])
        item.monthly_searches = []
        assert passes_recent_activity_filter(item) is False


class TestFilterKeywords:
    def test_full_pipeline(self) -> None:
        items = [
            _make_item("비트코인 수수료", 320, "LOW"),
            _make_item("업비트 수수료", 500, "LOW"),
            _make_item("비트코인 뉴스", 1000, "LOW"),
            _make_item("이더리움 방법", 50, "LOW"),
            _make_item("리플 투자", 200, "HIGH"),
        ]
        result = filter_keywords(
            items=items,
            include_words=["수수료", "방법"],
            exclude_words=["뉴스"],
            brand_words=["업비트"],
            min_avg_monthly_searches=100,
            allowed_competitions=["LOW", "MEDIUM"],
        )
        keywords = [r.keyword for r in result]
        assert "비트코인 수수료" in keywords
        assert "업비트 수수료" not in keywords
        assert "비트코인 뉴스" not in keywords
        assert "이더리움 방법" not in keywords
        assert "리플 투자" not in keywords
