import os

from fastapi import APIRouter, Depends, HTTPException, Request
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.agents.input_agent.agent import process_input
from app.agents.input_agent.parsers import parse_whatsapp_webhook
from app.database import get_db

router = APIRouter()

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "civixpulse123")


# 1. Meta verification route
@router.get("/webhook")
async def verify_webhook(request: Request) -> int:
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return int(challenge)

    raise HTTPException(status_code=403, detail="Verification failed")


# 2. Receive incoming messages
@router.post("/webhook")
async def whatsapp_webhook(
    payload: dict,
    db: AsyncIOMotorDatabase = Depends(get_db),
) -> dict:
    parsed_inputs = parse_whatsapp_webhook(payload)
    if not parsed_inputs:
        return {"success": True, "message": "Ignored non-message event", "source": "whatsapp"}

    results = []
    for item in parsed_inputs:
        results.append(await process_input(item, db))

    return {
        "success": True,
        "message": "WhatsApp webhook processed",
        "source": "whatsapp",
        "processed_count": len(results),
        "results": results,
    }