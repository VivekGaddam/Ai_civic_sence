from datetime import UTC, datetime
from typing import Any

from app.agents.input_agent.schemas import InputAgentPayload


def _now() -> datetime:
    return datetime.now(UTC)


def _normalize_phone(phone: str | None) -> str | None:
    if not phone:
        return None
    cleaned = phone.strip()
    if cleaned.startswith("+"):
        return cleaned
    return f"+{cleaned}"


def parse_whatsapp_webhook(payload: dict[str, Any]) -> list[InputAgentPayload]:
    parsed_items: list[InputAgentPayload] = []
    entries = payload.get("entry", [])
    for entry in entries:
        changes = entry.get("changes", [])
        for change in changes:
            value = change.get("value", {})
            for message in value.get("messages", []):
                text_body = (message.get("text") or {}).get("body")
                if not text_body:
                    continue
                attachments: list[dict[str, Any]] = []
                for media_key in ("image", "video", "audio", "document", "sticker"):
                    media_payload = message.get(media_key)
                    if media_payload:
                        attachments.append({"type": media_key, **media_payload})
                parsed_items.append(
                    InputAgentPayload(
                        source="whatsapp",
                        sender_id=_normalize_phone(message.get("from")),
                        raw_text=text_body,
                        description=text_body,
                        attachments=attachments,
                        timestamp=_now(),
                        source_meta={"meta_message_id": message.get("id")},
                    )
                )
    return parsed_items


def parse_portal_payload(payload: dict[str, Any]) -> InputAgentPayload:
    description = payload.get("description", "")
    attachments = []
    if payload.get("image"):
        attachments.append({"type": "image", "url": payload["image"]})
    return InputAgentPayload(
        source="portal",
        sender_id=_normalize_phone(payload.get("phone")),
        citizen_name=payload.get("name"),
        raw_text=description,
        title=payload.get("issue_title"),
        description=description,
        address=payload.get("address"),
        attachments=attachments,
        timestamp=_now(),
        source_meta={"category": payload.get("category")},
    )


def parse_social_post(post: dict[str, Any]) -> InputAgentPayload:
    text = post.get("text", "")
    attachments = post.get("attachments") or []
    return InputAgentPayload(
        source="social",
        sender_id=post.get("username"),
        citizen_name=post.get("username"),
        raw_text=text,
        description=text,
        attachments=attachments,
        timestamp=post.get("created_at") or _now(),
        source_meta={"dummy_post_id": str(post.get("_id"))},
    )
