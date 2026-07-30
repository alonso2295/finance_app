from __future__ import annotations

import uuid
from abc import ABC, abstractmethod
from datetime import date

from app.domain.entities.report import FinancialReport, ReportLineItem


class ReportRepository(ABC):
    @abstractmethod
    def get_expenses(self, user_id: uuid.UUID, start_date: date, end_date: date) -> list[ReportLineItem]: ...

    @abstractmethod
    def get_incomes(self, user_id: uuid.UUID, start_date: date, end_date: date) -> list[ReportLineItem]: ...


class ReportBuilder(ABC):
    @abstractmethod
    def build(self, report: FinancialReport) -> bytes: ...
