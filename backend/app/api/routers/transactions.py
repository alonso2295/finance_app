from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.api.schemas.transaction import (
    PaginatedResponse,
    TransactionCreateRequest,
    TransactionResponse,
    TransactionUpdateRequest,
)
from app.application.exceptions import InvalidCategoryError, TransactionNotFoundError
from app.application.use_cases.create_transaction import CreateTransactionUseCase
from app.application.use_cases.delete_transaction import DeleteTransactionUseCase
from app.application.use_cases.list_transactions import ListTransactionsUseCase
from app.application.use_cases.update_transaction import UpdateTransactionUseCase
from app.domain.entities.enums import CategoryType
from app.domain.entities.user import User
from app.domain.repositories.transaction_repository import TransactionFilters
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.sqlalchemy_category_repository import (
    SqlAlchemyCategoryRepository,
)
from app.infrastructure.repositories.sqlalchemy_transaction_repository import (
    SqlAlchemyTransactionRepository,
)


def build_transaction_router(
    prefix: str, tag: str, model, category_type: CategoryType
) -> APIRouter:
    """Builds a full CRUD + list router for a transaction resource.

    Incomes and expenses (RF-004 to RF-009) are structurally identical
    (see database.md), so this factory is instantiated once per resource
    instead of duplicating the same five endpoints twice.
    """
    router = APIRouter(prefix=prefix, tags=[tag])

    def _transaction_repo(db: Session) -> SqlAlchemyTransactionRepository:
        return SqlAlchemyTransactionRepository(db, model)

    @router.get("", response_model=PaginatedResponse[TransactionResponse])
    def list_items(
        financial_month: int | None = Query(default=None, ge=1, le=12),
        financial_year: int | None = Query(default=None, ge=2000, le=2100),
        category_id: uuid.UUID | None = Query(default=None),
        page: int = Query(default=1, ge=1),
        page_size: int = Query(default=20, ge=1, le=20),
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ):
        use_case = ListTransactionsUseCase(_transaction_repo(db))
        result = use_case.execute(
            current_user.id,
            TransactionFilters(
                financial_month=financial_month,
                financial_year=financial_year,
                category_id=category_id,
            ),
            page,
            page_size,
        )
        return PaginatedResponse(
            items=result.items, total=result.total, page=result.page, page_size=result.page_size
        )

    @router.post("", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
    def create_item(
        payload: TransactionCreateRequest,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ):
        use_case = CreateTransactionUseCase(
            _transaction_repo(db), SqlAlchemyCategoryRepository(db), category_type
        )
        try:
            item = use_case.execute(
                current_user.id,
                payload.category_id,
                payload.amount,
                payload.description,
                payload.transaction_date,
                payload.financial_month,
                payload.financial_year,
            )
            db.commit()
        except InvalidCategoryError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="La categoría indicada no es válida"
            )
        return item

    @router.put("/{item_id}", response_model=TransactionResponse)
    def update_item(
        item_id: uuid.UUID,
        payload: TransactionUpdateRequest,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ):
        use_case = UpdateTransactionUseCase(
            _transaction_repo(db), SqlAlchemyCategoryRepository(db), category_type
        )
        try:
            item = use_case.execute(
                current_user.id,
                item_id,
                payload.category_id,
                payload.amount,
                payload.description,
                payload.transaction_date,
                payload.financial_month,
                payload.financial_year,
            )
            db.commit()
        except TransactionNotFoundError:
            db.rollback()
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movimiento no encontrado")
        except InvalidCategoryError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="La categoría indicada no es válida"
            )
        return item

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_item(
        item_id: uuid.UUID,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db),
    ):
        use_case = DeleteTransactionUseCase(_transaction_repo(db))
        try:
            use_case.execute(current_user.id, item_id)
            db.commit()
        except TransactionNotFoundError:
            db.rollback()
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movimiento no encontrado")

    return router
