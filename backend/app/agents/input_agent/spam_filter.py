import re
from collections import Counter


def is_spam_text(raw_text: str, clean_text: str) -> bool:
    text = (clean_text or raw_text or "").strip()
    if len(text) < 4:
        return True

    if re.fullmatch(r"[^\w]+", text):
        return True

    unique_chars = len(set(text.replace(" ", "")))
    if unique_chars <= 2 and len(text) >= 8:
        return True

    tokens = text.split()
    if not tokens:
        return True

    token_counts = Counter(tokens)
    top_count = token_counts.most_common(1)[0][1]
    if top_count >= 10:
        return True

    return False
