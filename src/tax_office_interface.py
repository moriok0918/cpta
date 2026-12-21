"""Tax-office boundary events for the fictional CPTA digital twin."""

from __future__ import annotations

FILING_TRANSITIONS = {
    "DRAFT": {"APPROVED"},
    "APPROVED": {"SUBMITTED"},
    "SUBMITTED": {"ACCEPTED", "ERROR"},
    "ERROR": {"CORRECTED"},
    "CORRECTED": {"SUBMITTED"},
    "ACCEPTED": set(),
}

AUDIT_TRANSITIONS = {
    "NOTICE_RECEIVED": {"SCHEDULING"},
    "SCHEDULING": {"DOCUMENTS_REQUESTED"},
    "DOCUMENTS_REQUESTED": {"DOCUMENTS_SUBMITTED"},
    "DOCUMENTS_SUBMITTED": {"CLOSED"},
    "CLOSED": set(),
}


def can_transition(kind: str, current: str, next_state: str) -> bool:
    table = FILING_TRANSITIONS if kind == "FILING" else AUDIT_TRANSITIONS
    return next_state in table.get(current, set())
