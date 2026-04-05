from __future__ import annotations


class GoogleAdsBaseError(Exception):
    def __init__(self, message: str, detail: str | None = None) -> None:
        self.message = message
        self.detail = detail
        super().__init__(message)


class InvalidConfigError(GoogleAdsBaseError):
    pass


class GoogleAdsAuthError(GoogleAdsBaseError):
    pass


class GoogleAdsRequestError(GoogleAdsBaseError):
    pass


class KeywordValidationError(GoogleAdsBaseError):
    pass
