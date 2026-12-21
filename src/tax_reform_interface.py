"""Tax reform interface for fictional CPTA scenarios."""

from __future__ import annotations

from datetime import date

SOURCE_RANK = {
    "PRIMARY": 1,
    "OFFICIAL_COMMENTARY": 2,
    "PROFESSIONAL_MEDIA": 3,
    "VENDOR": 4,
}

ENACTED_STATES = {"ENACTED", "EFFECTIVE", "GUIDANCE_PUBLISHED", "SOFTWARE_UPDATED"}


def _parse_date(value: str | None) -> date | None:
    return date.fromisoformat(value) if value else None


def applicable_reforms(reforms: list[dict], *, client: dict, target_date: date) -> dict:
    """Split reforms into applicable candidates and outline-only watch items."""
    applicable = []
    watch = []
    for reform in reforms:
        industries = reform.get("targetIndustries") or []
        fiscal_months = reform.get("targetFiscalYearEndMonths") or []
        if industries and client.get("industry") not in industries:
            continue
        if fiscal_months and client.get("fiscalYearEndMonth") not in fiscal_months:
            continue
        effective_from = _parse_date(reform.get("appliesFrom"))
        if reform["state"] == "OUTLINE":
            watch.append(reform["reformId"])
        elif reform["state"] in ENACTED_STATES and effective_from and target_date >= effective_from:
            applicable.append(reform["reformId"])
    return {"applicableReformIds": applicable, "watchReformIds": watch}


def source_is_decision_grade(reform: dict) -> bool:
    return SOURCE_RANK.get(reform.get("sourceTier"), 99) <= 2


def office_readiness(reform: dict) -> str:
    checks = reform.get("officeChecks", {})
    required = ["recognized", "clientsIdentified", "clientsNotified", "softwareUpdated", "trainingCompleted"]
    if all(checks.get(key) for key in required) and not checks.get("openQuestions"):
        return "READY"
    if checks.get("recognized"):
        return "IN_PROGRESS"
    return "UNRECOGNIZED"
