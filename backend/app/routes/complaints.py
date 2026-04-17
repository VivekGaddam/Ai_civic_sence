from datetime import UTC, datetime

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.database import get_db
from app.schemas.complaint import ComplaintStatusUpdate

router = APIRouter()


def serialize_complaint(doc: dict) -> dict:
    doc["id"] = str(doc.pop("_id"))
    return doc


@router.get("")
async def list_complaints(
    status: str | None = Query(default=None),
    db: AsyncIOMotorDatabase = Depends(get_db),
) -> dict:
    filters = {"status": status} if status else {}
    cursor = db.complaints.find(filters).sort("created_at", -1)
    items = [serialize_complaint(item) async for item in cursor]
    return {"success": True, "count": len(items), "data": items}


@router.get("/{complaint_id}")
async def get_complaint(complaint_id: str, db: AsyncIOMotorDatabase = Depends(get_db)) -> dict:
    query = {"complaint_id": complaint_id}
    if ObjectId.is_valid(complaint_id):
        query = {"_id": ObjectId(complaint_id)}
    complaint = await db.complaints.find_one(query)
    if complaint is None:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return {"success": True, "data": serialize_complaint(complaint)}


@router.put("/{complaint_id}/status")
async def update_complaint_status(
    complaint_id: str,
    payload: ComplaintStatusUpdate,
    db: AsyncIOMotorDatabase = Depends(get_db),
) -> dict:
    query = {"complaint_id": complaint_id}
    if ObjectId.is_valid(complaint_id):
        query = {"_id": ObjectId(complaint_id)}

    result = await db.complaints.update_one(
        query,
        {"$set": {"status": payload.status, "updated_at": datetime.now(UTC)}},
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Complaint not found")

    return {"success": True, "message": "Complaint status updated"}
