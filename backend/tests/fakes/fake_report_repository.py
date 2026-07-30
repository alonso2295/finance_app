from __future__ import annotations

import uuid
from datetime import date

from app.domain.entities.report import ReportLineItem
from app.domain.repositories.report_repository import ReportRepository


class FakeReportRepository(ReportRepository):
    def __init__(self):
        self._expenses: list[tuple[uuid.UUID, ReportLineItem]] = []
        self._incomes: list[tuple[uuid.UUID, ReportLineItem]] = []

    def seed_expense(self, user_id: uuid.UUID, item: ReportLineItem) -> None:
        self._expenses.append((user_id, item))

    def seed_income(self, user_id: uuid.UUID, item: ReportLineItem) -> None:
        self._incomes.append((user_id, item))

    def _filter(
        self,
        entries: list[tuple[uuid.UUID, ReportLineItem]],
        user_id: uuid.UUID,
        start_date: date,
        end_date: date,
    ) -> list[ReportLineItem]:
        return [
            item
            for owner_id, item in entries
            if owner_id == user_id and start_date <= item.transaction_date <= end_date
        ]

    def get_expenses(self, user_id: uuid.UUID, start_date: date, end_date: date) -> list[ReportLineItem]:
        return self._filter(self._expenses, user_id, start_date, end_date)

    def get_incomes(self, user_id: uuid.UUID, start_date: date, end_date: date) -> list[ReportLineItem]:
        return self._filter(self._incomes, user_id, start_date, end_date)
