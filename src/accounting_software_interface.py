"""Accounting-software boundary model for the fictional CPTA digital twin."""

from __future__ import annotations


def import_journal_entries(existing_ids: set[str], entries: list[dict]) -> tuple[list[dict], list[dict]]:
    """Import entries idempotently; return (accepted, errors)."""
    accepted: list[dict] = []
    errors: list[dict] = []
    seen = set(existing_ids)
    for entry in entries:
        entry_id = entry["journalEntryId"]
        if entry_id in seen:
            continue
        if entry["debitYen"] != entry["creditYen"]:
            errors.append({"journalEntryId": entry_id, "error": "UNBALANCED"})
            continue
        if not entry.get("standardAccount"):
            errors.append({"journalEntryId": entry_id, "error": "UNKNOWN_ACCOUNT"})
            continue
        seen.add(entry_id)
        accepted.append(entry)
    return accepted, errors
