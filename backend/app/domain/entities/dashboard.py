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
class PeriodSummary:
    total_income: Decimal
    total_expenses: Decimal


@dataclass
class TopExpenseCategory:
    category_name: str
    amount: Decimal


@dataclass
class DashboardKpis:
    expense_change_percentage: Decimal | None
    top_expense_category_current_month: TopExpenseCategory | None
    top_expense_category_previous_month: TopExpenseCategory | None


@dataclass
class CategoryBreakdownItem:
    category_id: uuid.UUID
    category_name: str
    color: str | None
    total: Decimal


@dataclass
class MonthlyEvolutionItem:
    financial_month: int
    financial_year: int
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
