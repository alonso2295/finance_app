from __future__ import annotations

import uuid
from datetime import date
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.domain.entities.dashboard import (
    CategoryBreakdownItem,
    DashboardSummary,
    MonthlyEvolutionItem,
    RecentTransactionItem,
)
from app.domain.repositories.dashboard_repository import DashboardRepository
from app.infrastructure.database.models import CategoryModel, ExpenseModel, IncomeModel

ZERO = Decimal("0")


def _months_between(start_date: date, end_date: date) -> list[tuple[int, int]]:
    months: list[tuple[int, int]] = []
    year, month = start_date.year, start_date.month
    while (year, month) <= (end_date.year, end_date.month):
        months.append((year, month))
        if month == 12:
            year, month = year + 1, 1
        else:
            month += 1
    return months


class SqlAlchemyDashboardRepository(DashboardRepository):
    def __init__(self, db: Session):
        self._db = db

    def _sum_amount(self, model, user_id: uuid.UUID, start_date: date, end_date: date) -> Decimal:
        total = self._db.scalar(
            select(func.coalesce(func.sum(model.amount), ZERO)).where(
                model.user_id == user_id,
                model.transaction_date >= start_date,
                model.transaction_date <= end_date,
            )
        )
        return total or ZERO

    def get_summary(
        self, user_id: uuid.UUID, start_date: date, end_date: date
    ) -> DashboardSummary:
        total_income = self._sum_amount(IncomeModel, user_id, start_date, end_date)
        total_expenses = self._sum_amount(ExpenseModel, user_id, start_date, end_date)
        return DashboardSummary(
            total_income=total_income,
            total_expenses=total_expenses,
            balance=total_income - total_expenses,
        )

    def get_expenses_by_category(
        self, user_id: uuid.UUID, start_date: date, end_date: date
    ) -> list[CategoryBreakdownItem]:
        rows = self._db.execute(
            select(
                CategoryModel.id,
                CategoryModel.name,
                CategoryModel.color,
                func.sum(ExpenseModel.amount).label("total"),
            )
            .join(ExpenseModel, ExpenseModel.category_id == CategoryModel.id)
            .where(
                ExpenseModel.user_id == user_id,
                ExpenseModel.transaction_date >= start_date,
                ExpenseModel.transaction_date <= end_date,
            )
            .group_by(CategoryModel.id, CategoryModel.name, CategoryModel.color)
            .order_by(func.sum(ExpenseModel.amount).desc())
        ).all()

        return [
            CategoryBreakdownItem(category_id=row.id, category_name=row.name, color=row.color, total=row.total)
            for row in rows
        ]

    def get_monthly_evolution(
        self, user_id: uuid.UUID, start_date: date, end_date: date
    ) -> list[MonthlyEvolutionItem]:
        income_rows = {
            (year, month): total
            for year, month, total in self._db.execute(
                select(IncomeModel.financial_year, IncomeModel.financial_month, func.sum(IncomeModel.amount))
                .where(
                    IncomeModel.user_id == user_id,
                    IncomeModel.transaction_date >= start_date,
                    IncomeModel.transaction_date <= end_date,
                )
                .group_by(IncomeModel.financial_year, IncomeModel.financial_month)
            ).all()
        }
        expense_rows = {
            (year, month): total
            for year, month, total in self._db.execute(
                select(ExpenseModel.financial_year, ExpenseModel.financial_month, func.sum(ExpenseModel.amount))
                .where(
                    ExpenseModel.user_id == user_id,
                    ExpenseModel.transaction_date >= start_date,
                    ExpenseModel.transaction_date <= end_date,
                )
                .group_by(ExpenseModel.financial_year, ExpenseModel.financial_month)
            ).all()
        }

        return [
            MonthlyEvolutionItem(
                financial_month=month,
                financial_year=year,
                total_income=income_rows.get((year, month), ZERO),
                total_expenses=expense_rows.get((year, month), ZERO),
            )
            for year, month in _months_between(start_date, end_date)
        ]

    def get_recent_transactions(
        self, user_id: uuid.UUID, limit: int
    ) -> list[RecentTransactionItem]:
        def _fetch(model, type_label: str) -> list[RecentTransactionItem]:
            rows = self._db.execute(
                select(
                    model.id,
                    model.amount,
                    model.description,
                    model.transaction_date,
                    CategoryModel.name,
                )
                .join(CategoryModel, CategoryModel.id == model.category_id)
                .where(model.user_id == user_id)
                .order_by(model.transaction_date.desc(), model.created_at.desc())
                .limit(limit)
            ).all()
            return [
                RecentTransactionItem(
                    id=row[0],
                    type=type_label,
                    category_name=row[4],
                    amount=row[1],
                    description=row[2],
                    transaction_date=row[3],
                )
                for row in rows
            ]

        combined = _fetch(IncomeModel, "INCOME") + _fetch(ExpenseModel, "EXPENSE")
        combined.sort(key=lambda item: item.transaction_date, reverse=True)
        return combined[:limit]
