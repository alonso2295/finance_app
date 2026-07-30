from __future__ import annotations

import uuid
from datetime import date

from app.domain.entities.report import FinancialReport
from app.domain.repositories.report_repository import ReportBuilder, ReportRepository


class GenerateFinancialReportUseCase:
    def __init__(self, report_repository: ReportRepository, report_builder: ReportBuilder):
        self._report_repository = report_repository
        self._report_builder = report_builder

    def execute(self, user_id: uuid.UUID, start_date: date, end_date: date) -> bytes:
        report = FinancialReport(
            expenses=self._report_repository.get_expenses(user_id, start_date, end_date),
            incomes=self._report_repository.get_incomes(user_id, start_date, end_date),
            start_date=start_date,
            end_date=end_date,
        )
        return self._report_builder.build(report)
