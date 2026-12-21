import json
import unittest
from pathlib import Path

from src.monthly_check import monthly_check_findings


class MonthlyCheckTest(unittest.TestCase):
    def test_example_findings(self):
        path = Path("references/profiles/monthly-check-example.json")
        data = json.loads(path.read_text(encoding="utf-8"))
        findings = monthly_check_findings(data)
        types = {finding["type"] for finding in findings}
        self.assertIn("BALANCE_CHANGE", types)
        self.assertIn("DUPLICATE_CANDIDATE", types)
        self.assertIn("STALE_DOCUMENT", types)


if __name__ == "__main__":
    unittest.main()
