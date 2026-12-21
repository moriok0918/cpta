"""Client communication and tax-return check projections."""

from __future__ import annotations


def document_request_draft(client: dict, findings: list[dict], pending_documents: list[dict]) -> dict:
    items = []
    for document in pending_documents:
        items.append(f"{document['kind']} ({document['documentId']})")
    for finding in findings:
        if finding["type"] == "BALANCE_CHANGE":
            items.append(f"{finding['account']}の増減理由")
        elif finding["type"] == "DUPLICATE_CANDIDATE":
            items.append(f"{finding['date']} {finding['account']}の重複確認")
    return {
        "clientId": client["clientId"],
        "subject": "月次確認事項のお願い",
        "items": items,
        "requiresTaxAccountantApproval": True,
    }


def tax_return_check(*, statements: dict, book_errors: list[dict], import_errors: list[dict], reform_blockers: list[str]) -> list[dict]:
    findings = []
    if not statements["balanceSheet"]["balanced"]:
        findings.append({"type": "BALANCE_SHEET_NOT_BALANCED"})
    if statements.get("unknownAccounts"):
        findings.append({"type": "UNKNOWN_ACCOUNTS", "accounts": statements["unknownAccounts"]})
    if book_errors:
        findings.append({"type": "BOOK_ERRORS", "count": len(book_errors)})
    if import_errors:
        findings.append({"type": "IMPORT_ERRORS", "count": len(import_errors)})
    if reform_blockers:
        findings.append({"type": "TAX_REFORM_NOT_READY", "reformIds": reform_blockers})
    return findings
