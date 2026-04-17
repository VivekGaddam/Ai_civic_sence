import logging
from typing import Any

logger = logging.getLogger(__name__)


async def forward_to_context_validation(payload: dict[str, Any]) -> None:
    logger.info(
        "Forwarding intake payload to context-validation agent: source=%s sender=%s",
        payload.get("source"),
        payload.get("sender_id"),
    )
