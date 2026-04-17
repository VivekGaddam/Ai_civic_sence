from typing import Any


def verify_complaint_payload(payload: dict[str, Any]) -> tuple[bool, list[str]]:
    missing: list[str] = []
    if not payload.get("message"):
        missing.append("message")
    if not payload.get("address"):
        missing.append("address")
    return len(missing) == 0, missing
