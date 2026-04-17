import re
from datetime import UTC, datetime


def utc_now() -> datetime:
    return datetime.now(UTC)


def normalize_spaces(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()
