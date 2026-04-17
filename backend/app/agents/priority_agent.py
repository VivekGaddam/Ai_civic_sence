def score_priority(complaint: dict) -> str:
    text = f"{complaint.get('clean_message', '')} {complaint.get('raw_message', '')}".lower()
    category = complaint.get("category", "").lower()

    if "live wire" in text and "school" in text:
        return "Critical"
    if "no water" in text or ("water" in text and "outage" in text):
        return "High"
    if category == "water":
        return "High"
    if category == "sanitation":
        return "Medium"
    if category == "electricity" and "streetlight" in text:
        return "Low"
    if category == "electricity":
        return "Medium"
    return "Medium"
