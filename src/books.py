"""Journal, ledger, subsidiary book, and financial statement projections."""

from __future__ import annotations

from collections import defaultdict

ACCOUNT_CATEGORIES = {
    "現金預金": "ASSET",
    "売掛金": "ASSET",
    "棚卸資産": "ASSET",
    "固定資産": "ASSET",
    "買掛金": "LIABILITY",
    "借入金": "LIABILITY",
    "資本金": "EQUITY",
    "売上高": "REVENUE",
    "仕入高": "EXPENSE",
    "外注費": "EXPENSE",
    "交際費": "EXPENSE",
    "減価償却費": "EXPENSE",
}


def general_ledger(journal: list[dict], opening_balances: dict[str, int] | None = None) -> dict[str, dict]:
    """Project journal entries into general-ledger balances.

    Balance sign convention: debit-positive.
    """
    opening_balances = opening_balances or {}
    ledger: dict[str, dict] = {}
    for account, opening in opening_balances.items():
        ledger[account] = {"openingYen": opening, "debitYen": 0, "creditYen": 0, "closingYen": opening}
    for entry in journal:
        debit_account = entry["debitAccount"]
        credit_account = entry["creditAccount"]
        amount = entry["amountYen"]
        for account in (debit_account, credit_account):
            ledger.setdefault(account, {"openingYen": 0, "debitYen": 0, "creditYen": 0, "closingYen": 0})
        ledger[debit_account]["debitYen"] += amount
        ledger[debit_account]["closingYen"] += amount
        ledger[credit_account]["creditYen"] += amount
        ledger[credit_account]["closingYen"] -= amount
    return ledger


def subsidiary_book(journal: list[dict], account: str) -> dict[str, int]:
    """Project journal entries into counterparty detail for one account."""
    detail: dict[str, int] = defaultdict(int)
    for entry in journal:
        if entry["debitAccount"] == account:
            detail[entry["counterparty"]] += entry["amountYen"]
        if entry["creditAccount"] == account:
            detail[entry["counterparty"]] -= entry["amountYen"]
    return dict(detail)


def financial_statements(ledger: dict[str, dict]) -> dict:
    """Project ledger balances into BS, PL, and a simplified cash-flow statement."""
    totals = {"ASSET": 0, "LIABILITY": 0, "EQUITY": 0, "REVENUE": 0, "EXPENSE": 0}
    unknown = []
    for account, row in ledger.items():
        category = ACCOUNT_CATEGORIES.get(account)
        if category is None:
            unknown.append(account)
            continue
        balance = row["closingYen"]
        if category in {"ASSET", "EXPENSE"}:
            totals[category] += balance
        else:
            totals[category] += -balance
    net_income = totals["REVENUE"] - totals["EXPENSE"]
    cash_row = ledger.get("現金預金", {"openingYen": 0, "closingYen": 0})
    cash_change = cash_row["closingYen"] - cash_row["openingYen"]
    return {
        "balanceSheet": {
            "assetsYen": totals["ASSET"],
            "liabilitiesYen": totals["LIABILITY"],
            "equityYen": totals["EQUITY"],
            "netIncomeYen": net_income,
            "balanced": totals["ASSET"] == totals["LIABILITY"] + totals["EQUITY"] + net_income,
        },
        "incomeStatement": {
            "revenueYen": totals["REVENUE"],
            "expensesYen": totals["EXPENSE"],
            "netIncomeYen": net_income,
        },
        "cashFlowStatement": {
            "operatingYen": cash_change,
            "investingYen": 0,
            "financingYen": 0,
            "cashChangeYen": cash_change,
        },
        "unknownAccounts": unknown,
    }
