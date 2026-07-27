from __future__ import annotations

import uuid
from datetime import date, datetime, timezone
from decimal import Decimal

from app.domain.entities.transaction import Transaction
from app.domain.repositories.transaction_repository import (
    TransactionFilters,
    TransactionPage,
    TransactionRepository,
)


class FakeTransactionRepository(TransactionRepository):
    def __init__(self):
        self._items: dict[uuid.UUID, Transaction] = {}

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
        now = datetime.now(timezone.utc)
        item = Transaction(
            id=uuid.uuid4(),
            user_id=user_id,
            category_id=category_id,
            amount=amount,
            description=description,
            transaction_date=transaction_date,
            financial_month=financial_month,
            financial_year=financial_year,
            created_at=now,
            updated_at=now,
        )
        self._items[item.id] = item
        return item

    def get_by_id(self, transaction_id: uuid.UUID) -> Transaction | None:
        return self._items.get(transaction_id)

    def list_by_user(
        self, user_id: uuid.UUID, filters: TransactionFilters, page: int, page_size: int
    ) -> TransactionPage:
        items = [t for t in self._items.values() if t.user_id == user_id]
        if filters.financial_month is not None:
            items = [t for t in items if t.financial_month == filters.financial_month]
        if filters.financial_year is not None:
            items = [t for t in items if t.financial_year == filters.financial_year]
        if filters.category_id is not None:
            items = [t for t in items if t.category_id == filters.category_id]

        items.sort(key=lambda t: t.transaction_date, reverse=True)
        total = len(items)
        start = (page - 1) * page_size
        page_items = items[start : start + page_size]
        return TransactionPage(items=page_items, total=total, page=page, page_size=page_size)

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
        item = self._items[transaction_id]
        item.category_id = category_id
        item.amount = amount
        item.description = description
        item.transaction_date = transaction_date
        item.financial_month = financial_month
        item.financial_year = financial_year
        return item

    def delete(self, transaction_id: uuid.UUID) -> None:
        self._items.pop(transaction_id, None)
