from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class TransactionCreateRequest(BaseModel):
    category_id: uuid.UUID
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    description: str | None = Field(default=None, max_length=2000)
    transaction_date: date
    financial_month: int = Field(ge=1, le=12)
    financial_year: int = Field(ge=2000, le=2100)


class TransactionUpdateRequest(TransactionCreateRequest):
    pass


class TransactionResponse(BaseModel):
    id: uuid.UUID
    category_id: uuid.UUID
    amount: Decimal
    description: str | None
    transaction_date: date
    financial_month: int
    financial_year: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PaginatedResponse(BaseModel, Generic[T]):
    items: list[T]
    total: int
    page: int
    page_size: int
