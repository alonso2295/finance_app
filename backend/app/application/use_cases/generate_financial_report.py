from __future__ import annotations

import uuid
from datetime import date

from app.domain.entities.report import FinancialReport
from app.domain.repositories.report_repository import ReportBuilder, ReportRepository

REPORT_YEARS_SPAN = 3


class GenerateFinancialReportUseCase:
    def __init__(self, report_repository: ReportRepository, report_builder: ReportBuilder):
        self._report_repository = report_repository
        self._report_builder = report_builder

    def execute(self, user_id: uuid.UUID, today: date | None = None) -> bytes:
        today = today or date.today()
        year_to = today.year
        year_from = year_to - (REPORT_YEARS_SPAN - 1)

        report = FinancialReport(
            expenses=self._report_repository.get_expenses(user_id, year_from, year_to),
            incomes=self._report_repository.get_incomes(user_id, year_from, year_to),
            year_from=year_from,
            year_to=year_to,
        )
        return self._report_builder.build(report)
