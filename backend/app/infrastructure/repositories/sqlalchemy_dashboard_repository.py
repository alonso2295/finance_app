from __future__ import annotations

import uuid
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


class SqlAlchemyDashboardRepository(DashboardRepository):
    def __init__(self, db: Session):
        self._db = db

    def _sum_amount(self, model, user_id: uuid.UUID, financial_month: int, financial_year: int) -> Decimal:
        total = self._db.scalar(
            select(func.coalesce(func.sum(model.amount), ZERO)).where(
                model.user_id == user_id,
                model.financial_month == financial_month,
                model.financial_year == financial_year,
            )
        )
        return total or ZERO

    def get_summary(
        self, user_id: uuid.UUID, financial_month: int, financial_year: int
    ) -> DashboardSummary:
        total_income = self._sum_amount(IncomeModel, user_id, financial_month, financial_year)
        total_expenses = self._sum_amount(ExpenseModel, user_id, financial_month, financial_year)
        return DashboardSummary(
            total_income=total_income,
            total_expenses=total_expenses,
            balance=total_income - total_expenses,
        )

    def get_expenses_by_category(
        self, user_id: uuid.UUID, financial_month: int, financial_year: int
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
                ExpenseModel.financial_month == financial_month,
                ExpenseModel.financial_year == financial_year,
            )
            .group_by(CategoryModel.id, CategoryModel.name, CategoryModel.color)
            .order_by(func.sum(ExpenseModel.amount).desc())
        ).all()

        return [
            CategoryBreakdownItem(category_id=row.id, category_name=row.name, color=row.color, total=row.total)
            for row in rows
        ]

    def get_monthly_evolution(
        self, user_id: uuid.UUID, financial_year: int
    ) -> list[MonthlyEvolutionItem]:
        income_rows = dict(
            self._db.execute(
                select(IncomeModel.financial_month, func.sum(IncomeModel.amount))
                .where(IncomeModel.user_id == user_id, IncomeModel.financial_year == financial_year)
                .group_by(IncomeModel.financial_month)
            ).all()
        )
        expense_rows = dict(
            self._db.execute(
                select(ExpenseModel.financial_month, func.sum(ExpenseModel.amount))
                .where(ExpenseModel.user_id == user_id, ExpenseModel.financial_year == financial_year)
                .group_by(ExpenseModel.financial_month)
            ).all()
        )

        return [
            MonthlyEvolutionItem(
                financial_month=month,
                total_income=income_rows.get(month, ZERO),
                total_expenses=expense_rows.get(month, ZERO),
            )
            for month in range(1, 13)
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
