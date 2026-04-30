from __future__ import annotations

def classify_text(text: str) -> str:
    """Very small heuristic classifier based on tokens in the text."""
    t = text.lower()
    if "שעות" in t or "סה" in t:
        return "TYPE_B"
    if "סיכום" in t or "סה" in t:
        return "TYPE_A"
    # default
    return "TYPE_A"


__all__ = ["classify_text"]
