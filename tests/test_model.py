import unittest

from src.cpta_model import Approval, InformationClass, Role, ai_use_allowed, can_send_externally
from src.state_update import risk_level


class ModelTest(unittest.TestCase):
    def test_my_number_never_goes_to_ai(self):
        self.assertFalse(ai_use_allowed(InformationClass.MY_NUMBER, enterprise_environment=True))

    def test_confidential_requires_enterprise_environment(self):
        self.assertFalse(ai_use_allowed(InformationClass.CONFIDENTIAL, enterprise_environment=False))
        self.assertTrue(ai_use_allowed(InformationClass.CONFIDENTIAL, enterprise_environment=True))

    def test_external_send_requires_tax_accountant_approval(self):
        self.assertFalse(can_send_externally(None))
        staff = Approval("a1", "t1", "staff-1", Role.STAFF, "APPROVED")
        self.assertFalse(can_send_externally(staff))
        tax = Approval("a2", "t1", "tax-accountant-1", Role.TAX_ACCOUNTANT, "APPROVED")
        self.assertTrue(can_send_externally(tax))

    def test_risk_level(self):
        self.assertEqual(risk_level(document_backlog=0, days_to_deadline=30, open_findings=0), "LOW")
        self.assertEqual(risk_level(document_backlog=5, days_to_deadline=5, open_findings=3), "HIGH")


if __name__ == "__main__":
    unittest.main()
