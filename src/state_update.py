"""Standard client-state update for fictional scenarios."""

from __future__ import annotations


def risk_level(*, document_backlog: int, days_to_deadline: int, open_findings: int) -> str:
    score = document_backlog + open_findings * 2
    if days_to_deadline <= 7:
        score += 5
    elif days_to_deadline <= 14:
        score += 2
    if score >= 10:
        return "HIGH"
    if score >= 4:
        return "MEDIUM"
    return "LOW"
