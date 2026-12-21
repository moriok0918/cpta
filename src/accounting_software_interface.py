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


def apply_account_mappings(entries: list[dict], mappings: list[dict]) -> tuple[list[dict], list[dict]]:
    """Map vendor account names to standard accounts; unknown mappings stay errors."""
    table = {row["vendorAccount"]: row["standardAccount"] for row in mappings}
    mapped, errors = [], []
    for entry in entries:
        item = dict(entry)
        for vendor_key, standard_key in [
            ("vendorAccount", "standardAccount"),
            ("vendorDebitAccount", "debitAccount"),
            ("vendorCreditAccount", "creditAccount"),
        ]:
            if vendor_key in item:
                if item[vendor_key] not in table:
                    errors.append({"journalEntryId": item["journalEntryId"], "error": "UNKNOWN_ACCOUNT_MAPPING", "vendorAccount": item[vendor_key]})
                    item = None
                    break
                item[standard_key] = table[item[vendor_key]]
        if item is not None:
            if "standardAccount" not in item and "debitAccount" in item:
                item["standardAccount"] = item["debitAccount"]
            mapped.append(item)
    return mapped, errors
