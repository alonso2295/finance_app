from __future__ import annotations

import uuid

from app.domain.repositories.transaction_repository import (
    TransactionFilters,
    TransactionPage,
    TransactionRepository,
)


class ListTransactionsUseCase:
    def __init__(self, transaction_repo: TransactionRepository):
        self._transaction_repo = transaction_repo

    def execute(
        self,
        user_id: uuid.UUID,
        filters: TransactionFilters,
        page: int,
        page_size: int,
    ) -> TransactionPage:
        return self._transaction_repo.list_by_user(user_id, filters, page, page_size)
