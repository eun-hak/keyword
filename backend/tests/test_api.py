"""API 엔드포인트 통합 테스트 골격."""
import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


class TestHealthEndpoint:
    def test_health_returns_ok(self, client: TestClient) -> None:
        resp = client.get("/health")
        assert resp.status_code == 200
        body = resp.json()
        assert body["success"] is True
        assert body["message"] == "ok"


class TestFilterEndpoint:
    def test_filter_with_valid_data(self, client: TestClient) -> None:
        payload = {
            "items": [
                {
                    "keyword": "비트코인 수수료",
                    "avg_monthly_searches": 320,
                    "competition": "LOW",
                    "monthly_searches": [
                        {"year": 2025, "month": 10, "searches": 100},
                        {"year": 2025, "month": 11, "searches": 120},
                        {"year": 2025, "month": 12, "searches": 140},
                    ],
                },
                {
                    "keyword": "비트코인 뉴스",
                    "avg_monthly_searches": 1000,
                    "competition": "LOW",
                    "monthly_searches": [
                        {"year": 2025, "month": 10, "searches": 200},
                        {"year": 2025, "month": 11, "searches": 210},
                        {"year": 2025, "month": 12, "searches": 220},
                    ],
                },
            ],
            "include_words": ["수수료"],
            "exclude_words": ["뉴스"],
            "brand_words": [],
            "min_avg_monthly_searches": 100,
            "allowed_competitions": ["LOW", "MEDIUM"],
        }
        resp = client.post("/keywords/filter", json=payload)
        assert resp.status_code == 200
        body = resp.json()
        assert body["success"] is True
        assert body["filtered_count"] == 1
        assert body["items"][0]["keyword"] == "비트코인 수수료"
