import unittest

from src.books import financial_statements, general_ledger, subsidiary_book


JOURNAL = [
    {"date": "2026-11-01", "debitAccount": "現金預金", "creditAccount": "資本金", "amountYen": 1000000, "counterparty": "架空株主"},
    {"date": "2026-11-05", "debitAccount": "売掛金", "creditAccount": "売上高", "amountYen": 330000, "counterparty": "架空取引先A"},
    {"date": "2026-11-10", "debitAccount": "仕入高", "creditAccount": "買掛金", "amountYen": 110000, "counterparty": "架空仕入先"},
    {"date": "2026-11-20", "debitAccount": "現金預金", "creditAccount": "売掛金", "amountYen": 330000, "counterparty": "架空取引先A"},
]


class BooksTest(unittest.TestCase):
    def test_ledger_and_statements_balance(self):
        ledger = general_ledger(JOURNAL)
        statements = financial_statements(ledger)
        self.assertTrue(statements["balanceSheet"]["balanced"])
        self.assertEqual(statements["incomeStatement"]["netIncomeYen"], 220000)
        self.assertEqual(statements["cashFlowStatement"]["cashChangeYen"], 1330000)
        self.assertEqual(statements["unknownAccounts"], [])

    def test_subsidiary_book_matches_ledger(self):
        ledger = general_ledger(JOURNAL)
        detail = subsidiary_book(JOURNAL, "売掛金")
        self.assertEqual(sum(detail.values()), ledger["売掛金"]["closingYen"])


if __name__ == "__main__":
    unittest.main()
