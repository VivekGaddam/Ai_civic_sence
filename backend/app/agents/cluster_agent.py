from typing import Any


async def detect_duplicates(_: Any, clean_message: str, address: str | None) -> list[dict]:
    # Placeholder for future semantic clustering and duplicate detection.
    if not clean_message:
        return []
    return [{"hint": "No semantic cluster configured yet", "address": address}]
