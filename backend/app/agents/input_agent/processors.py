import re

from app.utils.helpers import normalize_spaces

TYPO_MAP = {
    "pls": "please",
    "plz": "please",
    "watr": "water",
    "stret": "street",
    "lite": "light",
}


def normalize_text(message: str) -> str:
    text = normalize_spaces(message.lower())
    for wrong, correct in TYPO_MAP.items():
        text = re.sub(rf"\b{wrong}\b", correct, text)
    text = re.sub(r"ward(\d+)", r"ward \1", text)
    return normalize_spaces(text)


def detect_category(text: str) -> str:
    category_rules = {
        "water": ["water", "no water", "leakage", "pipe burst"],
        "sanitation": ["garbage", "trash", "waste", "unclean"],
        "electricity": ["streetlight", "power", "live wire", "electric"],
        "roads": ["pothole", "broken road", "road damaged"],
        "drainage": ["drainage", "sewage", "drain overflow"],
    }
    for category, keywords in category_rules.items():
        if any(keyword in text for keyword in keywords):
            return category
    return "general"


def extract_location(text: str, address: str | None = None) -> str | None:
    if address and address.strip():
        return address.strip()

    patterns = [
        r"(ward\s*\d+)",
        r"(zone\s*\d+)",
        r"(near\s+[a-zA-Z0-9\s]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            return normalize_spaces(match.group(1))
    return None
