import unittest
from datetime import date

from src.annual_calendar import (
    busyness,
    corporate_interim_deadline,
    corporate_tax_deadline,
    individual_tax_deadline,
    inheritance_tax_deadline,
    seasonal_risk_multiplier,
    statutory_report_deadline,
    withholding_special_deadlines,
)


class AnnualCalendarTest(unittest.TestCase):
    def test_busyness_peaks_in_march(self):
        self.assertEqual(busyness(3), 5)
        self.assertEqual(busyness(8), 1)
        self.assertGreater(seasonal_risk_multiplier(3), seasonal_risk_multiplier(8))

    def test_deadlines(self):
        self.assertEqual(individual_tax_deadline(2026), date(2027, 3, 15))
        self.assertEqual(corporate_tax_deadline(2027, 3), date(2027, 5, 31))
        self.assertEqual(corporate_tax_deadline(2027, 3, extension=True), date(2027, 6, 30))
        self.assertEqual(corporate_interim_deadline(2027, 4), date(2027, 11, 30))
        self.assertEqual(statutory_report_deadline(2026), date(2027, 2, 1))
        self.assertEqual(withholding_special_deadlines(2027)[0], date(2027, 7, 12))
        self.assertEqual(inheritance_tax_deadline(date(2026, 12, 22)), date(2027, 10, 22))


if __name__ == "__main__":
    unittest.main()
