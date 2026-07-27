from __future__ import annotations

import uuid
from datetime import date
from decimal import Decimal

from app.application.exceptions import InvalidCategoryError, TransactionNotFoundError
from app.domain.entities.enums import CategoryType
from app.domain.entities.transaction import Transaction
from app.domain.repositories.category_repository import CategoryRepository
from app.domain.repositories.transaction_repository import TransactionRepository


class UpdateTransactionUseCase:
    def __init__(
        self,
        transaction_repo: TransactionRepository,
        category_repo: CategoryRepository,
        expected_category_type: CategoryType,
    ):
        self._transaction_repo = transaction_repo
        self._category_repo = category_repo
        self._expected_category_type = expected_category_type

    def execute(
        self,
        user_id: uuid.UUID,
        transaction_id: uuid.UUID,
        category_id: uuid.UUID,
        amount: Decimal,
        description: str | None,
        transaction_date: date,
        financial_month: int,
        financial_year: int,
    ) -> Transaction:
        transaction = self._transaction_repo.get_by_id(transaction_id)
        if transaction is None or transaction.user_id != user_id:
            raise TransactionNotFoundError("Movimiento no encontrado")

        category = self._category_repo.get_by_id(category_id)
        if (
            category is None
            or category.user_id != user_id
            or category.type != self._expected_category_type
        ):
            raise InvalidCategoryError("La categoría indicada no es válida")

        return self._transaction_repo.update(
            transaction_id,
            category_id,
            amount,
            description,
            transaction_date,
            financial_month,
            financial_year,
        )
