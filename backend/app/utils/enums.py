from __future__ import annotations

from enum import Enum


class CompetitionLevel(str, Enum):
    UNSPECIFIED = "UNSPECIFIED"
    UNKNOWN = "UNKNOWN"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


GEO_TARGET_CONSTANTS: dict[str, str] = {
    "KR": "2410",   # South Korea
    "US": "2840",
    "JP": "2392",
}

LANGUAGE_CONSTANTS: dict[str, str] = {
    "ko": "1012",   # Korean
    "en": "1000",
    "ja": "1005",
}
