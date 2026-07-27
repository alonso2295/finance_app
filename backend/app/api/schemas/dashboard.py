from __future__ import annotations

import uuid
from datetime import date
from decimal import Decimal

from pydantic import BaseModel


class DashboardSummaryResponse(BaseModel):
    total_income: Decimal
    total_expenses: Decimal
    balance: Decimal

    model_config = {"from_attributes": True}


class CategoryBreakdownResponse(BaseModel):
    category_id: uuid.UUID
    category_name: str
    color: str | None
    total: Decimal

    model_config = {"from_attributes": True}


class MonthlyEvolutionResponse(BaseModel):
    financial_month: int
    total_income: Decimal
    total_expenses: Decimal

    model_config = {"from_attributes": True}


class RecentTransactionResponse(BaseModel):
    id: uuid.UUID
    type: str
    category_name: str
    amount: Decimal
    description: str | None
    transaction_date: date

    model_config = {"from_attributes": True}


class DashboardResponse(BaseModel):
    summary: DashboardSummaryResponse
    expenses_by_category: list[CategoryBreakdownResponse]
    monthly_evolution: list[MonthlyEvolutionResponse]
    recent_transactions: list[RecentTransactionResponse]
