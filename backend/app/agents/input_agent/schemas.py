from datetime import UTC, datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


class InputAgentPayload(BaseModel):
    source: Literal["whatsapp", "portal", "social"]
    sender_id: str | None = None
    citizen_name: str | None = None
    raw_text: str
    clean_text: str | None = None
    title: str | None = None
    description: str | None = None
    address: str | None = None
    attachments: list[dict[str, Any] | str] = Field(default_factory=list)
    language: Literal["en", "hi", "te", "unknown"] = "unknown"
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
    source_meta: dict[str, Any] = Field(default_factory=dict)
