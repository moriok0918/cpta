"""End-to-end fictional workflow connecting CPTA components."""

from __future__ import annotations

from src.accounting_software_interface import import_journal_entries
from src.cpta_model import Approval, Role, can_send_externally
from src.monthly_check import monthly_check_findings
from src.state_update import risk_level
from src.tax_office_interface import can_transition


def standard_entries_to_monthly_check(
    *,
    client_id: str,
    period: str,
    entries: list[dict],
    balances: list[dict],
    pending_documents: list[dict],
) -> dict:
    """Adapt standard journal entries to the monthly-check input shape."""
    return {
        "clientId": client_id,
        "period": period,
        "balances": balances,
        "journalEntries": [
            {
                "date": entry["date"],
                "counterparty": entry["counterparty"],
                "amountYen": entry["debitYen"],
                "account": entry["standardAccount"],
            }
            for entry in entries
        ],
        "pendingDocuments": pending_documents,
    }


def run_monthly_workflow(
    *,
    client: dict,
    tax_accountant: dict,
    period: str,
    standard_entries: list[dict],
    balances: list[dict],
    pending_documents: list[dict],
    days_to_deadline: int,
    approval_decision: str = "APPROVED",
) -> dict:
    """Run import -> monthly check -> approval gate -> filing gate -> audit log."""
    accepted, import_errors = import_journal_entries(set(), standard_entries)
    monthly_input = standard_entries_to_monthly_check(
        client_id=client["clientId"],
        period=period,
        entries=accepted,
        balances=balances,
        pending_documents=pending_documents,
    )
    findings = monthly_check_findings(monthly_input)
    approval = Approval(
        approval_id=f"approval-{client['clientId']}-{period}",
        target_id=f"monthly-check-{client['clientId']}-{period}",
        approver_id=tax_accountant["taxAccountantId"],
        approver_role=Role.TAX_ACCOUNTANT,
        decision=approval_decision,
    )
    send_allowed = can_send_externally(approval)
    filing_state = "DRAFT"
    if send_allowed and can_transition("FILING", filing_state, "APPROVED"):
        filing_state = "APPROVED"
    if send_allowed and can_transition("FILING", filing_state, "SUBMITTED"):
        filing_state = "SUBMITTED"
    return {
        "clientId": client["clientId"],
        "period": period,
        "acceptedEntryIds": [entry["journalEntryId"] for entry in accepted],
        "importErrors": import_errors,
        "findings": findings,
        "approvalThreshold": tax_accountant["approvalConfidenceThreshold"],
        "sendAllowed": send_allowed,
        "filingState": filing_state,
        "riskLevel": risk_level(
            document_backlog=len(pending_documents),
            days_to_deadline=days_to_deadline,
            open_findings=len(findings),
        ),
        "auditLog": [
            {"actorId": "ai-1", "action": "IMPORT_JOURNAL_ENTRIES", "targetId": client["clientId"]},
            {"actorId": "ai-1", "action": "MONTHLY_CHECK", "targetId": approval.target_id},
            {
                "actorId": tax_accountant["taxAccountantId"],
                "action": f"APPROVAL_{approval_decision}",
                "targetId": approval.target_id,
            },
        ],
    }
