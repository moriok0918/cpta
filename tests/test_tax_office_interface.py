import unittest

from src.tax_office_interface import can_transition


class TaxOfficeInterfaceTest(unittest.TestCase):
    def test_filing_requires_approval_before_submit(self):
        self.assertFalse(can_transition("FILING", "DRAFT", "SUBMITTED"))
        self.assertTrue(can_transition("FILING", "APPROVED", "SUBMITTED"))
        self.assertTrue(can_transition("FILING", "SUBMITTED", "ACCEPTED"))

    def test_audit_flow(self):
        self.assertTrue(can_transition("AUDIT", "NOTICE_RECEIVED", "SCHEDULING"))
        self.assertFalse(can_transition("AUDIT", "NOTICE_RECEIVED", "CLOSED"))


if __name__ == "__main__":
    unittest.main()
