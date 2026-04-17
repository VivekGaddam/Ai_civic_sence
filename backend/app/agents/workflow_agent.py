from typing import Any


CATEGORY_TO_DEPARTMENT = {
    "water": "Water Department",
    "electricity": "Electricity Department",
    "roads": "Roads Department",
    "sanitation": "Sanitation Department",
    "drainage": "Drainage Department",
}


async def assign_workflow(db: Any, complaint: dict[str, Any]) -> dict[str, str | None]:
    category = complaint.get("category", "general")
    department = CATEGORY_TO_DEPARTMENT.get(category, "General Administration")

    officer = await db.officers.find_one(
        {"department": department, "active": True},
        sort=[("workload", 1)],
    )
    if officer:
        await db.officers.update_one(
            {"_id": officer["_id"]},
            {"$inc": {"workload": 1}},
        )
        return {"assigned_department": department, "assigned_officer": officer["name"]}

    return {"assigned_department": department, "assigned_officer": None}
