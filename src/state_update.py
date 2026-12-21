"""Standard client-state update for fictional scenarios."""

from __future__ import annotations

from src.annual_calendar import seasonal_risk_multiplier


def risk_level(*, document_backlog: int, days_to_deadline: int, open_findings: int, month: int | None = None) -> str:
    score = document_backlog + open_findings * 2
    if month is not None:
        score *= seasonal_risk_multiplier(month)
    if days_to_deadline <= 7:
        score += 5
    elif days_to_deadline <= 14:
        score += 2
    if score >= 10:
        return "HIGH"
    if score >= 4:
        return "MEDIUM"
    return "LOW"
