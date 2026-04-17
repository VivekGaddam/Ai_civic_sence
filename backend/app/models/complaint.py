from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ComplaintModel(BaseModel):
    source: str
    citizen_name: str | None = None
    phone: str | None = None
    username: str | None = None
    raw_message: str
    clean_message: str
    category: str
    address: str | None = None
    priority: str | None = None
    status: str = "pending"
    assigned_officer: str | None = None
    assigned_department: str | None = None
    proof_url: str | None = None
    missing_fields: list[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

    def to_mongo(self) -> dict[str, Any]:
        return self.model_dump()
