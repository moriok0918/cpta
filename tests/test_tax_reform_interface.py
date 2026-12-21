import unittest
from datetime import date

from src.tax_reform_interface import applicable_reforms, office_readiness, source_is_decision_grade


class TaxReformInterfaceTest(unittest.TestCase):
    def test_applicability_and_source_hierarchy(self):
        client = {"industry": "飲食業", "fiscalYearEndMonth": 12}
        reforms = [
            {"reformId": "r-outline", "state": "OUTLINE", "appliesFrom": "2027-04-01", "sourceTier": "PROFESSIONAL_MEDIA"},
            {"reformId": "r-enacted", "state": "EFFECTIVE", "appliesFrom": "2026-04-01", "sourceTier": "PRIMARY", "targetIndustries": ["飲食業"]},
            {"reformId": "r-other", "state": "EFFECTIVE", "appliesFrom": "2026-04-01", "sourceTier": "PRIMARY", "targetIndustries": ["製造業"]},
        ]
        result = applicable_reforms(reforms, client=client, target_date=date(2026, 12, 22))
        self.assertEqual(result["applicableReformIds"], ["r-enacted"])
        self.assertEqual(result["watchReformIds"], ["r-outline"])
        self.assertTrue(source_is_decision_grade(reforms[1]))
        self.assertFalse(source_is_decision_grade(reforms[0]))

    def test_office_readiness(self):
        reform = {"officeChecks": {"recognized": True, "clientsIdentified": True, "clientsNotified": True, "softwareUpdated": True, "trainingCompleted": True, "openQuestions": []}}
        self.assertEqual(office_readiness(reform), "READY")
        reform["officeChecks"]["openQuestions"] = ["経過措置"]
        self.assertEqual(office_readiness(reform), "IN_PROGRESS")


if __name__ == "__main__":
    unittest.main()
