from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class ReportLineItem:
    transaction_date: date
    financial_month: int
    financial_year: int
    category_name: str
    description: str | None
    amount: Decimal


@dataclass
class FinancialReport:
    expenses: list[ReportLineItem]
    incomes: list[ReportLineItem]
    start_date: date
    end_date: date
