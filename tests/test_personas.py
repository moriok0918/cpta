import json
import unittest
from pathlib import Path


class PersonaTest(unittest.TestCase):
    def test_personas_are_linked(self):
        accountants = json.loads(Path("references/profiles/tax-accountants.json").read_text(encoding="utf-8"))
        clients = json.loads(Path("references/profiles/client-personas.json").read_text(encoding="utf-8"))
        accountant_ids = {item["taxAccountantId"] for item in accountants}
        self.assertTrue(accountants)
        self.assertTrue(clients)
        for client in clients:
            self.assertIn(client["assignedTaxAccountantId"], accountant_ids)
        for accountant in accountants:
            self.assertGreaterEqual(accountant["approvalConfidenceThreshold"], 0)
            self.assertLessEqual(accountant["approvalConfidenceThreshold"], 1)


if __name__ == "__main__":
    unittest.main()
