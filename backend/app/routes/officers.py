from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase

from app.database import get_db

router = APIRouter()


@router.get("/dashboard")
async def officers_dashboard(db: AsyncIOMotorDatabase = Depends(get_db)) -> dict:
    pipeline = [
        {"$match": {"active": True}},
        {
            "$group": {
                "_id": "$department",
                "officer_count": {"$sum": 1},
                "total_workload": {"$sum": "$workload"},
            }
        },
    ]
    by_department = [item async for item in db.officers.aggregate(pipeline)]

    officers = [item async for item in db.officers.find({"active": True}).sort("workload", 1)]
    for officer in officers:
        officer["id"] = str(officer.pop("_id"))

    return {
        "success": True,
        "summary": by_department,
        "officers": officers,
    }
