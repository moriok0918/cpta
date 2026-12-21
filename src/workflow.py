"""End-to-end fictional workflow connecting CPTA components."""

from __future__ import annotations

from datetime import date

from src.accounting_software_interface import import_journal_entries
from src.annual_calendar import busyness, corporate_tax_deadline
from src.books import financial_statements, general_ledger
from src.cpta_model import Approval, Role, can_send_externally
from src.monthly_check import monthly_check_findings
from src.state_update import risk_level
from src.tax_office_interface import can_transition
from src.tax_reform_interface import applicable_reforms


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
    balances: list[dict] | None = None,
    pending_documents: list[dict] | None = None,
    days_to_deadline: int | None = None,
    approval_decision: str = "APPROVED",
    current_date: date | None = None,
    ai_confidence: float = 0.9,
    opening_balances: dict[str, int] | None = None,
    tax_reforms: list[dict] | None = None,
) -> dict:
    """Run import -> monthly check -> approval gate -> filing gate -> audit log."""
    balances = balances or []
    pending_documents = pending_documents or []
    accepted, import_errors = import_journal_entries(set(), standard_entries)
    journal = []
    book_errors = []
    for entry in accepted:
        if "debitAccount" in entry and "creditAccount" in entry:
            journal.append({
                "date": entry["date"],
                "debitAccount": entry["debitAccount"],
                "creditAccount": entry["creditAccount"],
                "amountYen": entry["debitYen"],
                "counterparty": entry["counterparty"],
            })
        else:
            book_errors.append({"journalEntryId": entry["journalEntryId"], "error": "MISSING_DEBIT_CREDIT_ACCOUNT"})
    ledger = general_ledger(journal, opening_balances)
    statements = financial_statements(ledger)
    previous_by_account = {row["account"]: row["previousYen"] for row in balances}
    derived_balances = [
        {"account": account, "currentYen": abs(row["closingYen"]), "previousYen": previous_by_account.get(account, 0)}
        for account, row in ledger.items()
    ]
    supplied_only = [row for row in balances if row["account"] not in ledger]
    balances = derived_balances + supplied_only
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
    approval_threshold = tax_accountant["approvalConfidenceThreshold"]
    requires_review = ai_confidence < approval_threshold
    send_allowed = can_send_externally(approval) and not requires_review
    period_year, period_month = map(int, period.split("-"))
    current_date = current_date or date(period_year, period_month, 1)
    deadline = corporate_tax_deadline(period_year, client["fiscalYearEndMonth"])
    if deadline < current_date:
        deadline = corporate_tax_deadline(period_year + 1, client["fiscalYearEndMonth"])
    if days_to_deadline is None:
        days_to_deadline = (deadline - current_date).days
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
        "approvalThreshold": approval_threshold,
        "aiConfidence": ai_confidence,
        "requiresReview": requires_review,
        "sendAllowed": send_allowed,
        "generalLedger": ledger,
        "financialStatements": statements,
        "bookErrors": book_errors,
        "deadline": deadline.isoformat(),
        "daysToDeadline": days_to_deadline,
        "busyness": busyness(current_date.month),
        "taxReforms": applicable_reforms(tax_reforms or [], client=client, target_date=current_date),
        "filingState": filing_state,
        "riskLevel": risk_level(
            document_backlog=len(pending_documents),
            days_to_deadline=days_to_deadline,
            open_findings=len(findings),
            month=current_date.month,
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
