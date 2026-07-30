from __future__ import annotations

import uuid
from abc import ABC, abstractmethod
from datetime import date

from app.domain.entities.dashboard import (
    CategoryBreakdownItem,
    DashboardSummary,
    MonthlyEvolutionItem,
    RecentTransactionItem,
)


class DashboardRepository(ABC):
    @abstractmethod
    def get_summary(
        self, user_id: uuid.UUID, start_date: date, end_date: date
    ) -> DashboardSummary: ...

    @abstractmethod
    def get_expenses_by_category(
        self, user_id: uuid.UUID, start_date: date, end_date: date
    ) -> list[CategoryBreakdownItem]: ...

    @abstractmethod
    def get_monthly_evolution(
        self, user_id: uuid.UUID, start_date: date, end_date: date
    ) -> list[MonthlyEvolutionItem]: ...

    @abstractmethod
    def get_recent_transactions(
        self, user_id: uuid.UUID, limit: int
    ) -> list[RecentTransactionItem]: ...
