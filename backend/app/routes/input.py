from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.agents.input_agent.agent import process_input
from app.agents.input_agent.parsers import parse_portal_payload, parse_social_post
from app.agents.input_agent.schemas import InputAgentPayload
from app.database import get_db
from app.schemas.input import InputResult, PortalInput, SocialPullResult, WhatsAppTestInput

router = APIRouter()


@router.post("/portal", response_model=InputResult)
async def create_portal_complaint(
    payload: PortalInput, db: AsyncIOMotorDatabase = Depends(get_db)
) -> dict:
    parsed = parse_portal_payload(payload.model_dump())
    return await process_input(parsed, db)


@router.post("/test/portal", response_model=InputResult)
async def create_portal_test_input(
    payload: PortalInput, db: AsyncIOMotorDatabase = Depends(get_db)
) -> dict:
    parsed = parse_portal_payload(payload.model_dump())
    return await process_input(parsed, db)


@router.post("/test/whatsapp", response_model=InputResult)
async def create_whatsapp_test_input(
    payload: WhatsAppTestInput, db: AsyncIOMotorDatabase = Depends(get_db)
) -> dict:
    parsed = InputAgentPayload(
        source="whatsapp",
        sender_id=payload.phone,
        raw_text=payload.message,
        description=payload.message,
        attachments=[],
    )
    return await process_input(parsed, db)


@router.post("/social/pull", response_model=SocialPullResult)
async def pull_social_inputs(db: AsyncIOMotorDatabase = Depends(get_db)) -> dict:
    cursor = db.dummy_posts.find({"processed": False})
    posts = await cursor.to_list(length=200)

    results: list[dict] = []
    for post in posts:
        parsed = parse_social_post(post)
        result = await process_input(parsed, db)
        results.append({"dummy_post_id": str(post.get("_id")), **result})
        await db.dummy_posts.update_one(
            {"_id": post["_id"]},
            {"$set": {"processed": True}},
        )

    return {
        "success": True,
        "message": "Social dummy posts pulled successfully",
        "source": "social",
        "processed_count": len(posts),
        "results": results,
    }
