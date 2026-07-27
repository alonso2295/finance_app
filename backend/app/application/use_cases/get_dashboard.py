from __future__ import annotations

import uuid
from dataclasses import dataclass

from app.domain.entities.dashboard import (
    CategoryBreakdownItem,
    DashboardSummary,
    MonthlyEvolutionItem,
    RecentTransactionItem,
)
from app.domain.repositories.dashboard_repository import DashboardRepository

RECENT_TRANSACTIONS_LIMIT = 10


@dataclass
class DashboardData:
    summary: DashboardSummary
    expenses_by_category: list[CategoryBreakdownItem]
    monthly_evolution: list[MonthlyEvolutionItem]
    recent_transactions: list[RecentTransactionItem]


class GetDashboardUseCase:
    def __init__(self, dashboard_repo: DashboardRepository):
        self._dashboard_repo = dashboard_repo

    def execute(self, user_id: uuid.UUID, financial_month: int, financial_year: int) -> DashboardData:
        return DashboardData(
            summary=self._dashboard_repo.get_summary(user_id, financial_month, financial_year),
            expenses_by_category=self._dashboard_repo.get_expenses_by_category(
                user_id, financial_month, financial_year
            ),
            monthly_evolution=self._dashboard_repo.get_monthly_evolution(user_id, financial_year),
            recent_transactions=self._dashboard_repo.get_recent_transactions(
                user_id, RECENT_TRANSACTIONS_LIMIT
            ),
        )
