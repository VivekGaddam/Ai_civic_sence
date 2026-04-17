import re

from app.utils.helpers import normalize_spaces

TYPO_MAP = {
    "pls": "please",
    "plz": "please",
    "watr": "water",
    "wrd": "ward",
    "govt": "government",
    "rd": "road",
}


def normalize_text(value: str) -> str:
    text = normalize_spaces(value.lower())
    text = re.sub(r"([!?.,$#@*])\1+", r"\1", text)
    text = re.sub(r"ward(\d+)", r"ward \1", text)
    for wrong, correct in TYPO_MAP.items():
        text = re.sub(rf"\b{re.escape(wrong)}\b", correct, text)
    return normalize_spaces(text)


def detect_language(text: str) -> str:
    if not text:
        return "unknown"
    if re.search(r"[\u0900-\u097F]", text):
        return "hi"
    if re.search(r"[\u0C00-\u0C7F]", text):
        return "te"
    if re.search(r"[a-zA-Z]", text):
        return "en"
    return "unknown"
