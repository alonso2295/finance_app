from __future__ import annotations

import uuid
from abc import ABC, abstractmethod

from app.domain.entities.dashboard import (
    CategoryBreakdownItem,
    DashboardSummary,
    MonthlyEvolutionItem,
    RecentTransactionItem,
)


class DashboardRepository(ABC):
    @abstractmethod
    def get_summary(
        self, user_id: uuid.UUID, financial_month: int, financial_year: int
    ) -> DashboardSummary: ...

    @abstractmethod
    def get_expenses_by_category(
        self, user_id: uuid.UUID, financial_month: int, financial_year: int
    ) -> list[CategoryBreakdownItem]: ...

    @abstractmethod
    def get_monthly_evolution(
        self, user_id: uuid.UUID, financial_year: int
    ) -> list[MonthlyEvolutionItem]: ...

    @abstractmethod
    def get_recent_transactions(
        self, user_id: uuid.UUID, limit: int
    ) -> list[RecentTransactionItem]: ...
