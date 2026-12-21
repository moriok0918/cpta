"""Annual calendar and deadline engine for fictional CPTA scenarios."""

from __future__ import annotations

import calendar
from datetime import date, timedelta

BUSYNESS = {1: 3, 2: 4, 3: 5, 4: 3, 5: 4, 6: 1, 7: 2, 8: 1, 9: 2, 10: 2, 11: 3, 12: 3}


def busyness(month: int) -> int:
    return BUSYNESS[month]


def _month_end(year: int, month: int) -> date:
    return date(year, month, calendar.monthrange(year, month)[1])


def _add_months(year: int, month: int, months: int) -> tuple[int, int]:
    total = (year * 12 + (month - 1)) + months
    return total // 12, total % 12 + 1


def _next_business_day(day: date) -> date:
    while day.weekday() >= 5:
        day += timedelta(days=1)
    return day


def individual_tax_deadline(year: int) -> date:
    """Deadline for individual return for income year `year`."""
    return _next_business_day(date(year + 1, 3, 15))


def corporate_tax_deadline(fiscal_year_end_year: int, fiscal_year_end_month: int, *, extension: bool = False) -> date:
    months = 3 if extension else 2
    year, month = _add_months(fiscal_year_end_year, fiscal_year_end_month, months)
    return _next_business_day(_month_end(year, month))


def corporate_interim_deadline(fiscal_year_start_year: int, fiscal_year_start_month: int) -> date:
    year, month = _add_months(fiscal_year_start_year, fiscal_year_start_month, 7)
    return _next_business_day(_month_end(year, month))


def statutory_report_deadline(year: int) -> date:
    return _next_business_day(date(year + 1, 1, 31))


def withholding_special_deadlines(year: int) -> list[date]:
    return [_next_business_day(date(year, 7, 10)), _next_business_day(date(year + 1, 1, 20))]


def inheritance_tax_deadline(start: date) -> date:
    year, month = _add_months(start.year, start.month, 10)
    day = min(start.day, calendar.monthrange(year, month)[1])
    return _next_business_day(date(year, month, day))


def seasonal_risk_multiplier(month: int) -> float:
    return 1.0 + (busyness(month) - 1) * 0.25
