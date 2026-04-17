from typing import Any

from pydantic import BaseModel, Field


class PortalInput(BaseModel):
    name: str
    phone: str
    issue_title: str
    description: str = Field(min_length=1)
    address: str
    category: str | None = None
    image: str | None = None


class WhatsAppTestInput(BaseModel):
    phone: str
    message: str = Field(min_length=1)


class InputResult(BaseModel):
    success: bool
    message: str
    source: str | None = None
    record_id: str | None = None


class SocialPullResult(BaseModel):
    success: bool
    message: str
    source: str = "social"
    processed_count: int
    results: list[dict[str, Any]]
