from typing import Any


def success_response(data: dict[str, Any]) -> dict[str, Any]:
    return {"success": True, **data}


def error_response(message: str, missing_fields: list[str] | None = None) -> dict[str, Any]:
    payload: dict[str, Any] = {"success": False, "message": message}
    if missing_fields:
        payload["missing_fields"] = missing_fields
    return payload
