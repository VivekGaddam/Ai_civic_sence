import re

from app.utils.helpers import normalize_spaces


def is_spam(message: str) -> bool:
    cleaned = normalize_spaces(message)
    if not cleaned:
        return True
    if len(cleaned) < 4:
        return True
    if re.fullmatch(r"[^\w]+", cleaned):
        return True
    return False


def validate_required_fields(message: str | None, address: str | None) -> list[str]:
    missing_fields: list[str] = []
    if not message or not message.strip():
        missing_fields.append("message")
    if not address or not address.strip():
        missing_fields.append("address")
    return missing_fields
