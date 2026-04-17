from typing import Any

from bson import ObjectId

from app.utils.helpers import utc_now


def format_complaint_id(mongo_id: ObjectId) -> str:
    short_id = str(mongo_id)[-6:].upper()
    return f"CMP{short_id}"


async def save_complaint(db: Any, complaint: dict[str, Any]) -> dict[str, Any]:
    now = utc_now()
    complaint["created_at"] = now
    complaint["updated_at"] = now
    result = await db.complaints.insert_one(complaint)
    stored = await db.complaints.find_one({"_id": result.inserted_id})
    if stored is None:
        raise RuntimeError("Failed to fetch inserted complaint.")
    generated_complaint_id = format_complaint_id(result.inserted_id)
    await db.complaints.update_one(
        {"_id": result.inserted_id},
        {"$set": {"complaint_id": generated_complaint_id}},
    )
    stored["complaint_id"] = generated_complaint_id
    return stored
