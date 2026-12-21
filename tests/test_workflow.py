import json
import unittest
from pathlib import Path

from src.workflow import run_monthly_workflow


class WorkflowTest(unittest.TestCase):
    def test_end_to_end_monthly_workflow(self):
        accountants = json.loads(Path("references/profiles/tax-accountants.json").read_text(encoding="utf-8"))
        clients = json.loads(Path("references/profiles/client-personas.json").read_text(encoding="utf-8"))
        client = next(item for item in clients if item["clientId"] == "client-example-2")
        result = run_monthly_workflow(
            client=client,
            tax_accountant=accountants[0],
            period="2026-11",
            standard_entries=[
                {
                    "journalEntryId": "j1",
                    "date": "2026-11-05",
                    "counterparty": "架空仕入先",
                    "standardAccount": "仕入高",
                    "debitYen": 110000,
                    "creditYen": 110000,
                },
                {
                    "journalEntryId": "j2",
                    "date": "2026-11-05",
                    "counterparty": "架空仕入先",
                    "standardAccount": "仕入高",
                    "debitYen": 110000,
                    "creditYen": 110000,
                },
            ],
            balances=[{"account": "交際費", "currentYen": 180000, "previousYen": 40000}],
            pending_documents=[{"documentId": "doc-1", "kind": "RECEIPT", "ageDays": 21}],
            days_to_deadline=10,
        )
        self.assertEqual(result["acceptedEntryIds"], ["j1", "j2"])
        self.assertTrue(result["sendAllowed"])
        self.assertEqual(result["filingState"], "SUBMITTED")
        self.assertEqual(result["approvalThreshold"], 0.85)
        self.assertTrue(result["findings"])
        self.assertEqual(len(result["auditLog"]), 3)

    def test_rejected_approval_blocks_filing(self):
        accountants = json.loads(Path("references/profiles/tax-accountants.json").read_text(encoding="utf-8"))
        clients = json.loads(Path("references/profiles/client-personas.json").read_text(encoding="utf-8"))
        result = run_monthly_workflow(
            client=clients[0],
            tax_accountant=accountants[0],
            period="2026-11",
            standard_entries=[],
            balances=[],
            pending_documents=[],
            days_to_deadline=30,
            approval_decision="REJECTED",
        )
        self.assertFalse(result["sendAllowed"])
        self.assertEqual(result["filingState"], "DRAFT")


if __name__ == "__main__":
    unittest.main()
