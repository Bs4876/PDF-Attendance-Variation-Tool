from __future__ import annotations

from typing import Iterable


def score_keywords(text: str, keywords: Iterable[str]) -> int:
    t = text.lower()
    return sum(1 for k in keywords if k.lower() in t)


def classify_text(text: str) -> str:
    """Return a type token 'TYPE_A' or 'TYPE_B' based on simple keyword scoring.

    This is intentionally simple and deterministic so tests can rely on it.
    """
    type_a_keywords = ["מנהל עבודה", "נוכחות", "סך שעות"]
    type_b_keywords = ["125%", "שעות נוס", "שבת"]

    a_score = score_keywords(text, type_a_keywords)
    b_score = score_keywords(text, type_b_keywords)

    return "TYPE_A" if a_score >= b_score else "TYPE_B"
