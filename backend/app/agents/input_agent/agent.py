from typing import Any

from app.agents.input_agent.dispatcher import forward_to_context_validation
from app.agents.input_agent.normalizer import detect_language, normalize_text
from app.agents.input_agent.schemas import InputAgentPayload
from app.agents.input_agent.spam_filter import is_spam_text
from app.agents.input_agent.storage import save_intake_record


async def process_input(payload: InputAgentPayload, db: Any) -> dict[str, Any]:
    clean_text = normalize_text(payload.raw_text)
    language = detect_language(clean_text)

    normalized_payload = payload.model_copy(
        update={
            "clean_text": clean_text,
            "description": payload.description or payload.raw_text,
            "language": language,
        }
    )

    if is_spam_text(normalized_payload.raw_text, normalized_payload.clean_text):
        return {"success": False, "message": "Ignored spam input"}

    stored_id = await save_intake_record(db, normalized_payload)
    await forward_to_context_validation(normalized_payload.model_dump())

    return {
        "success": True,
        "message": "Input processed successfully",
        "source": normalized_payload.source,
        "record_id": stored_id,
    }
