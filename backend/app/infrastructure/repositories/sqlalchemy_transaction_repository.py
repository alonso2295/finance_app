from __future__ import annotations

import uuid
from datetime import date
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.domain.entities.transaction import Transaction
from app.domain.repositories.transaction_repository import (
    TransactionFilters,
    TransactionPage,
    TransactionRepository,
)
from app.infrastructure.repositories.mappers import transaction_to_entity


class SqlAlchemyTransactionRepository(TransactionRepository):
    """Generic repository for the Income and Expense tables.

    They share an identical shape (see database.md), so a single
    implementation parametrized by the ORM model avoids duplicating
    the same queries twice.
    """

    def __init__(self, db: Session, model):
        self._db = db
        self._model = model

    def create(
        self,
        user_id: uuid.UUID,
        category_id: uuid.UUID,
        amount: Decimal,
        description: str | None,
        transaction_date: date,
        financial_month: int,
        financial_year: int,
    ) -> Transaction:
        model = self._model(
            user_id=user_id,
            category_id=category_id,
            amount=amount,
            description=description,
            transaction_date=transaction_date,
            financial_month=financial_month,
            financial_year=financial_year,
        )
        self._db.add(model)
        self._db.flush()
        self._db.refresh(model)
        return transaction_to_entity(model)

    def get_by_id(self, transaction_id: uuid.UUID) -> Transaction | None:
        model = self._db.get(self._model, transaction_id)
        return transaction_to_entity(model) if model else None

    def list_by_user(
        self,
        user_id: uuid.UUID,
        filters: TransactionFilters,
        page: int,
        page_size: int,
    ) -> TransactionPage:
        conditions = [self._model.user_id == user_id]
        if filters.financial_month is not None:
            conditions.append(self._model.financial_month == filters.financial_month)
        if filters.financial_year is not None:
            conditions.append(self._model.financial_year == filters.financial_year)
        if filters.category_id is not None:
            conditions.append(self._model.category_id == filters.category_id)

        total = self._db.scalar(
            select(func.count()).select_from(self._model).where(*conditions)
        )

        models = self._db.scalars(
            select(self._model)
            .where(*conditions)
            .order_by(self._model.transaction_date.desc(), self._model.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()

        return TransactionPage(
            items=[transaction_to_entity(m) for m in models],
            total=total or 0,
            page=page,
            page_size=page_size,
        )

    def update(
        self,
        transaction_id: uuid.UUID,
        category_id: uuid.UUID,
        amount: Decimal,
        description: str | None,
        transaction_date: date,
        financial_month: int,
        financial_year: int,
    ) -> Transaction:
        model = self._db.get(self._model, transaction_id)
        model.category_id = category_id
        model.amount = amount
        model.description = description
        model.transaction_date = transaction_date
        model.financial_month = financial_month
        model.financial_year = financial_year
        self._db.flush()
        self._db.refresh(model)
        return transaction_to_entity(model)

    def delete(self, transaction_id: uuid.UUID) -> None:
        model = self._db.get(self._model, transaction_id)
        if model is not None:
            self._db.delete(model)
            self._db.flush()
