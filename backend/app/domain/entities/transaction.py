from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass
class Transaction:
    id: uuid.UUID
    user_id: uuid.UUID
    category_id: uuid.UUID
    amount: Decimal
    description: str | None
    transaction_date: date
    financial_month: int
    financial_year: int
    created_at: datetime
    updated_at: datetime


@dataclass
class Income(Transaction):
    pass


@dataclass
class Expense(Transaction):
    pass
