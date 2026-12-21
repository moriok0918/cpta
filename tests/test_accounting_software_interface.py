import unittest

from src.accounting_software_interface import import_journal_entries


class AccountingSoftwareInterfaceTest(unittest.TestCase):
    def test_import_is_idempotent_and_checks_balance(self):
        entries = [
            {"journalEntryId": "j1", "debitYen": 110000, "creditYen": 110000, "standardAccount": "外注費"},
            {"journalEntryId": "j1", "debitYen": 110000, "creditYen": 110000, "standardAccount": "外注費"},
            {"journalEntryId": "j2", "debitYen": 1000, "creditYen": 900, "standardAccount": "交際費"},
            {"journalEntryId": "j3", "debitYen": 5000, "creditYen": 5000, "standardAccount": ""},
        ]
        accepted, errors = import_journal_entries(set(), entries)
        self.assertEqual([entry["journalEntryId"] for entry in accepted], ["j1"])
        self.assertEqual({error["error"] for error in errors}, {"UNBALANCED", "UNKNOWN_ACCOUNT"})


if __name__ == "__main__":
    unittest.main()
