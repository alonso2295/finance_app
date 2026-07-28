from __future__ import annotations

import uuid
from abc import ABC, abstractmethod

from app.domain.entities.report import FinancialReport, ReportLineItem


class ReportRepository(ABC):
    @abstractmethod
    def get_expenses(self, user_id: uuid.UUID, year_from: int, year_to: int) -> list[ReportLineItem]: ...

    @abstractmethod
    def get_incomes(self, user_id: uuid.UUID, year_from: int, year_to: int) -> list[ReportLineItem]: ...


class ReportBuilder(ABC):
    @abstractmethod
    def build(self, report: FinancialReport) -> bytes: ...
