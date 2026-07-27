from __future__ import annotations

import uuid

from app.application.exceptions import TransactionNotFoundError
from app.domain.repositories.transaction_repository import TransactionRepository


class DeleteTransactionUseCase:
    def __init__(self, transaction_repo: TransactionRepository):
        self._transaction_repo = transaction_repo

    def execute(self, user_id: uuid.UUID, transaction_id: uuid.UUID) -> None:
        transaction = self._transaction_repo.get_by_id(transaction_id)
        if transaction is None or transaction.user_id != user_id:
            raise TransactionNotFoundError("Movimiento no encontrado")

        self._transaction_repo.delete(transaction_id)
