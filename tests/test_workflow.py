import json
import unittest
from datetime import date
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
                    "debitAccount": "仕入高",
                    "creditAccount": "買掛金",
                    "debitYen": 110000,
                    "creditYen": 110000,
                },
                {
                    "journalEntryId": "j2",
                    "date": "2026-11-05",
                    "counterparty": "架空仕入先",
                    "standardAccount": "仕入高",
                    "debitAccount": "仕入高",
                    "creditAccount": "買掛金",
                    "debitYen": 110000,
                    "creditYen": 110000,
                },
            ],
            balances=[{"account": "交際費", "currentYen": 180000, "previousYen": 40000}],
            pending_documents=[{"documentId": "doc-1", "kind": "RECEIPT", "ageDays": 21}],
            current_date=date(2026, 12, 22),
            ai_confidence=0.9,
        )
        self.assertEqual(result["acceptedEntryIds"], ["j1", "j2"])
        self.assertFalse(result["sendAllowed"])
        self.assertEqual(result["filingState"], "DRAFT")
        self.assertIn("MONTHLY_CHECK_FINDINGS", result["gateBlockers"])
        self.assertEqual(result["approvalThreshold"], 0.85)
        self.assertTrue(result["findings"])
        self.assertEqual(len(result["auditLog"]), 3)
        self.assertEqual(result["generalLedger"]["仕入高"]["closingYen"], 220000)
        self.assertTrue(result["financialStatements"]["balanceSheet"]["balanced"])
        self.assertEqual(result["deadline"], "2027-03-01")
        self.assertEqual(result["busyness"], 3)
        self.assertTrue(result["requiresReview"])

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
            current_date=date(2026, 12, 22),
            approval_decision="REJECTED",
        )
        self.assertFalse(result["sendAllowed"])
        self.assertEqual(result["filingState"], "DRAFT")



    def test_low_confidence_blocks_external_send(self):
        accountants = json.loads(Path("references/profiles/tax-accountants.json").read_text(encoding="utf-8"))
        clients = json.loads(Path("references/profiles/client-personas.json").read_text(encoding="utf-8"))
        result = run_monthly_workflow(
            client=clients[0],
            tax_accountant=accountants[0],
            period="2026-11",
            standard_entries=[],
            pending_documents=[],
            current_date=date(2026, 12, 22),
            ai_confidence=0.5,
        )
        self.assertTrue(result["requiresReview"])
        self.assertFalse(result["sendAllowed"])
        self.assertEqual(result["filingState"], "DRAFT")


    def test_connection_gates_and_outputs(self):
        accountants = json.loads(Path("references/profiles/tax-accountants.json").read_text(encoding="utf-8"))
        clients = json.loads(Path("references/profiles/client-personas.json").read_text(encoding="utf-8"))
        result = run_monthly_workflow(
            client=clients[1],
            tax_accountant=accountants[0],
            period="2026-11",
            standard_entries=[{
                "journalEntryId": "j-map",
                "date": "2026-11-05",
                "counterparty": "架空仕入先",
                "vendorDebitAccount": "仕入",
                "vendorCreditAccount": "未払金",
                "debitYen": 110000,
                "creditYen": 110000,
            }],
            account_mappings=[
                {"vendorAccount": "仕入", "standardAccount": "仕入高"},
                {"vendorAccount": "未払金", "standardAccount": "買掛金"},
            ],
            pending_documents=[{"documentId": "doc-my", "kind": "MY_NUMBER", "ageDays": 1, "informationClass": "MY_NUMBER"}],
            current_date=date(2026, 12, 22),
            tax_reforms=[{
                "reformId": "r1", "taxType": "法人税", "state": "EFFECTIVE",
                "appliesFrom": "2026-04-01", "sourceTier": "PROFESSIONAL_MEDIA",
                "officeChecks": {"recognized": True},
            }],
            audit_state="NOTICE_RECEIVED",
            audit_next_state="SCHEDULING",
        )
        self.assertEqual(result["acceptedEntryIds"], ["j-map"])
        self.assertEqual(result["subsidiaryBooks"]["買掛金"]["架空仕入先"], -110000)
        self.assertEqual(result["blockedDocuments"][0]["error"], "AI_USE_NOT_ALLOWED")
        self.assertEqual(result["taxReformBlockers"], ["r1"])
        self.assertFalse(result["sendAllowed"])
        self.assertTrue(result["auditTransitionAllowed"])
        self.assertIn("corporateInterim", result["deadlines"])
        self.assertTrue(result["taxReturnCheckFindings"])


    def test_clean_workflow_can_submit(self):
        accountants = json.loads(Path("references/profiles/tax-accountants.json").read_text(encoding="utf-8"))
        clients = json.loads(Path("references/profiles/client-personas.json").read_text(encoding="utf-8"))
        result = run_monthly_workflow(
            client=clients[0],
            tax_accountant=accountants[0],
            period="2026-11",
            standard_entries=[],
            pending_documents=[],
            current_date=date(2026, 12, 22),
            ai_confidence=0.9,
        )
        self.assertEqual(result["gateBlockers"], [])
        self.assertTrue(result["sendAllowed"])
        self.assertEqual(result["filingState"], "SUBMITTED")


if __name__ == "__main__":
    unittest.main()
