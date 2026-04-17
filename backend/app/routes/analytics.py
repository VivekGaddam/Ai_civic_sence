from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.database import get_db

router = APIRouter()


@router.get("/summary")
async def analytics_summary(db: AsyncIOMotorDatabase = Depends(get_db)) -> dict:
    total = await db.complaints.count_documents({})
    pending = await db.complaints.count_documents({"status": "pending"})
    resolved = await db.complaints.count_documents({"status": "resolved"})

    by_category = [
        item
        async for item in db.complaints.aggregate(
            [{"$group": {"_id": "$category", "count": {"$sum": 1}}}, {"$sort": {"count": -1}}]
        )
    ]
    by_priority = [
        item
        async for item in db.complaints.aggregate(
            [{"$group": {"_id": "$priority", "count": {"$sum": 1}}}, {"$sort": {"count": -1}}]
        )
    ]

    return {
        "success": True,
        "summary": {
            "total_complaints": total,
            "pending": pending,
            "resolved": resolved,
        },
        "category_breakdown": by_category,
        "priority_breakdown": by_priority,
    }
