from typing import Any

from app.agents.input_agent.schemas import InputAgentPayload
from app.utils.helpers import utc_now


async def save_intake_record(db: Any, payload: InputAgentPayload) -> str:
    document = payload.model_dump()
    now = utc_now()
    document["created_at"] = now
    document["updated_at"] = now
    result = await db.intake_records.insert_one(document)
    return str(result.inserted_id)
