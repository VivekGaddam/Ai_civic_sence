from datetime import datetime

from pydantic import BaseModel, Field


class ComplaintStatusUpdate(BaseModel):
    status: str


class ComplaintOut(BaseModel):
    id: str
    source: str
    citizen_name: str | None = None
    phone: str | None = None
    username: str | None = None
    raw_message: str
    clean_message: str
    category: str
    address: str | None = None
    priority: str | None = None
    status: str
    assigned_officer: str | None = None
    assigned_department: str | None = None
    proof_url: str | None = None
    missing_fields: list[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime
