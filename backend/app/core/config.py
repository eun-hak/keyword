from __future__ import annotations

from pathlib import Path
from typing import Optional

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


_ROOT_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(_ROOT_DIR / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    google_ads_developer_token: str
    google_ads_client_id: str
    google_ads_client_secret: str
    google_ads_refresh_token: str
    google_ads_customer_id: str
    google_ads_login_customer_id: Optional[str] = None
    google_ads_use_proto_plus: bool = True

    app_env: str = "local"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    frontend_origin: str = "http://localhost:5173"

    @field_validator("google_ads_customer_id", mode="before")
    @classmethod
    def strip_hyphens_from_customer_id(cls, v: str) -> str:
        return v.replace("-", "").strip()

    @field_validator("google_ads_login_customer_id", mode="before")
    @classmethod
    def normalize_login_customer_id(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        cleaned = v.replace("-", "").strip()
        if not cleaned or not cleaned.isdigit():
            return None
        return cleaned

    def mask(self, value: str, visible: int = 4) -> str:
        if len(value) <= visible:
            return "***"
        return value[:visible] + "*" * (len(value) - visible)


_settings: Settings | None = None


def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings()  # type: ignore[call-arg]
    return _settings
