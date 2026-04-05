from __future__ import annotations

from typing import Optional

from pydantic import BaseModel


class GoogleAdsTestResponse(BaseModel):
    success: bool
    message: str
    customer_id: Optional[str] = None
    detail: Optional[str] = None
