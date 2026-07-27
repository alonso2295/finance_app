from __future__ import annotations

import uuid
from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class DashboardSummary:
    total_income: Decimal
    total_expenses: Decimal
    balance: Decimal


@dataclass
class CategoryBreakdownItem:
    category_id: uuid.UUID
    category_name: str
    color: str | None
    total: Decimal


@dataclass
class MonthlyEvolutionItem:
    financial_month: int
    total_income: Decimal
    total_expenses: Decimal


@dataclass
class RecentTransactionItem:
    id: uuid.UUID
    type: str  # "INCOME" | "EXPENSE"
    category_name: str
    amount: Decimal
    description: str | None
    transaction_date: date
