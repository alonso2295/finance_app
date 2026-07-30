from __future__ import annotations

import calendar
import uuid
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from app.domain.entities.dashboard import (
    CategoryBreakdownItem,
    DashboardKpis,
    DashboardSummary,
    MonthlyEvolutionItem,
    PeriodSummary,
    RecentTransactionItem,
    TopExpenseCategory,
)
from app.domain.repositories.dashboard_repository import DashboardRepository

RECENT_TRANSACTIONS_LIMIT = 10


@dataclass
class DashboardData:
    summary: DashboardSummary
    period_summary: PeriodSummary
    expenses_by_category: list[CategoryBreakdownItem]
    monthly_evolution: list[MonthlyEvolutionItem]
    recent_transactions: list[RecentTransactionItem]
    kpis: DashboardKpis


def _month_bounds(year: int, month: int) -> tuple[date, date]:
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, 1), date(year, month, last_day)


def _previous_month(year: int, month: int) -> tuple[int, int]:
    return (year - 1, 12) if month == 1 else (year, month - 1)


def _top_category(items: list[CategoryBreakdownItem]) -> TopExpenseCategory | None:
    if not items:
        return None
    top = items[0]
    return TopExpenseCategory(category_name=top.category_name, amount=top.total)


class GetDashboardUseCase:
    def __init__(self, dashboard_repo: DashboardRepository):
        self._dashboard_repo = dashboard_repo

    def execute(self, user_id: uuid.UUID, start_date: date, end_date: date) -> DashboardData:
        today = date.today()
        current_month_start, current_month_end = _month_bounds(today.year, today.month)
        previous_year, previous_month = _previous_month(today.year, today.month)
        previous_month_start, previous_month_end = _month_bounds(previous_year, previous_month)

        current_month_summary = self._dashboard_repo.get_summary(
            user_id, current_month_start, current_month_end
        )
        previous_month_summary = self._dashboard_repo.get_summary(
            user_id, previous_month_start, previous_month_end
        )
        period_totals = self._dashboard_repo.get_summary(user_id, start_date, end_date)

        current_month_categories = self._dashboard_repo.get_expenses_by_category(
            user_id, current_month_start, current_month_end
        )
        previous_month_categories = self._dashboard_repo.get_expenses_by_category(
            user_id, previous_month_start, previous_month_end
        )

        expense_change_percentage: Decimal | None = None
        if previous_month_summary.total_expenses > 0:
            expense_change_percentage = (
                (current_month_summary.total_expenses - previous_month_summary.total_expenses)
                / previous_month_summary.total_expenses
                * 100
            )

        return DashboardData(
            summary=current_month_summary,
            period_summary=PeriodSummary(
                total_income=period_totals.total_income,
                total_expenses=period_totals.total_expenses,
            ),
            expenses_by_category=self._dashboard_repo.get_expenses_by_category(
                user_id, start_date, end_date
            ),
            monthly_evolution=self._dashboard_repo.get_monthly_evolution(user_id, start_date, end_date),
            recent_transactions=self._dashboard_repo.get_recent_transactions(
                user_id, RECENT_TRANSACTIONS_LIMIT
            ),
            kpis=DashboardKpis(
                expense_change_percentage=expense_change_percentage,
                top_expense_category_current_month=_top_category(current_month_categories),
                top_expense_category_previous_month=_top_category(previous_month_categories),
            ),
        )
