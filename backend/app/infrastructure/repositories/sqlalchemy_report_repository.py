from __future__ import annotations

import uuid
from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.entities.report import ReportLineItem
from app.domain.repositories.report_repository import ReportRepository
from app.infrastructure.database.models import CategoryModel, ExpenseModel, IncomeModel


class SqlAlchemyReportRepository(ReportRepository):
    def __init__(self, db: Session):
        self._db = db

    def _fetch(
        self, model, user_id: uuid.UUID, start_date: date, end_date: date
    ) -> list[ReportLineItem]:
        rows = self._db.execute(
            select(
                model.transaction_date,
                model.financial_month,
                model.financial_year,
                CategoryModel.name,
                model.description,
                model.amount,
            )
            .join(CategoryModel, CategoryModel.id == model.category_id)
            .where(
                model.user_id == user_id,
                model.transaction_date >= start_date,
                model.transaction_date <= end_date,
            )
            .order_by(model.transaction_date.desc())
        ).all()

        return [
            ReportLineItem(
                transaction_date=row[0],
                financial_month=row[1],
                financial_year=row[2],
                category_name=row[3],
                description=row[4],
                amount=row[5],
            )
            for row in rows
        ]

    def get_expenses(self, user_id: uuid.UUID, start_date: date, end_date: date) -> list[ReportLineItem]:
        return self._fetch(ExpenseModel, user_id, start_date, end_date)

    def get_incomes(self, user_id: uuid.UUID, start_date: date, end_date: date) -> list[ReportLineItem]:
        return self._fetch(IncomeModel, user_id, start_date, end_date)
