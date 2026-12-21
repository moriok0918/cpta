"""Monthly-check anomaly detection for fictional clients."""

from __future__ import annotations

from collections import Counter


def monthly_check_findings(data: dict, *, change_threshold: float = 0.5, stale_days: int = 14) -> list[dict]:
    findings: list[dict] = []

    for balance in data.get("balances", []):
        previous = balance["previousYen"]
        current = balance["currentYen"]
        if previous and abs(current - previous) / abs(previous) >= change_threshold:
            findings.append(
                {
                    "type": "BALANCE_CHANGE",
                    "account": balance["account"],
                    "currentYen": current,
                    "previousYen": previous,
                }
            )

    keys = Counter(
        (entry["date"], entry["counterparty"], entry["amountYen"], entry["account"])
        for entry in data.get("journalEntries", [])
    )
    for (date, counterparty, amount, account), count in keys.items():
        if count > 1:
            findings.append(
                {
                    "type": "DUPLICATE_CANDIDATE",
                    "date": date,
                    "counterparty": counterparty,
                    "amountYen": amount,
                    "account": account,
                    "count": count,
                }
            )

    for document in data.get("pendingDocuments", []):
        if document["ageDays"] >= stale_days:
            findings.append(
                {
                    "type": "STALE_DOCUMENT",
                    "documentId": document["documentId"],
                    "kind": document["kind"],
                    "ageDays": document["ageDays"],
                }
            )

    return findings
