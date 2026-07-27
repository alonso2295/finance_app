from __future__ import annotations

import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from app.domain.entities.transaction import Transaction


@dataclass
class TransactionFilters:
    financial_month: int | None = None
    financial_year: int | None = None
    category_id: uuid.UUID | None = None


@dataclass
class TransactionPage:
    items: list[Transaction]
    total: int
    page: int
    page_size: int


class TransactionRepository(ABC):
    @abstractmethod
    def create(
        self,
        user_id: uuid.UUID,
        category_id: uuid.UUID,
        amount: Decimal,
        description: str | None,
        transaction_date: date,
        financial_month: int,
        financial_year: int,
    ) -> Transaction: ...

    @abstractmethod
    def get_by_id(self, transaction_id: uuid.UUID) -> Transaction | None: ...

    @abstractmethod
    def list_by_user(
        self,
        user_id: uuid.UUID,
        filters: TransactionFilters,
        page: int,
        page_size: int,
    ) -> TransactionPage: ...

    @abstractmethod
    def update(
        self,
        transaction_id: uuid.UUID,
        category_id: uuid.UUID,
        amount: Decimal,
        description: str | None,
        transaction_date: date,
        financial_month: int,
        financial_year: int,
    ) -> Transaction: ...

    @abstractmethod
    def delete(self, transaction_id: uuid.UUID) -> None: ...
