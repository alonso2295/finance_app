import io
import uuid
from datetime import date
from decimal import Decimal

import pytest
from openpyxl import load_workbook

from app.application.use_cases.generate_financial_report import GenerateFinancialReportUseCase
from app.domain.entities.report import FinancialReport, ReportLineItem
from app.domain.repositories.report_repository import ReportBuilder
from app.infrastructure.reporting.openpyxl_report_builder import OpenpyxlReportBuilder
from tests.fakes.fake_report_repository import FakeReportRepository


class FakeReportBuilder(ReportBuilder):
    def __init__(self):
        self.received_report: FinancialReport | None = None

    def build(self, report: FinancialReport) -> bytes:
        self.received_report = report
        return b"fake-bytes"


@pytest.fixture
def report_repo():
    return FakeReportRepository()


def _item(transaction_date: date) -> ReportLineItem:
    return ReportLineItem(
        transaction_date=transaction_date,
        financial_month=transaction_date.month,
        financial_year=transaction_date.year,
        category_name="Alimentación",
        description="Supermercado",
        amount=Decimal("45.50"),
    )


def test_report_covers_requested_date_range(report_repo):
    user_id = uuid.uuid4()
    for year in (2023, 2024, 2025, 2026):
        report_repo.seed_expense(user_id, _item(date(year, 1, 15)))
        report_repo.seed_income(user_id, _item(date(year, 1, 15)))

    builder = FakeReportBuilder()
    use_case = GenerateFinancialReportUseCase(report_repo, builder)

    result = use_case.execute(user_id, start_date=date(2024, 1, 1), end_date=date(2026, 7, 28))

    assert result == b"fake-bytes"
    assert builder.received_report.start_date == date(2024, 1, 1)
    assert builder.received_report.end_date == date(2026, 7, 28)
    assert {item.financial_year for item in builder.received_report.expenses} == {2024, 2025, 2026}
    assert {item.financial_year for item in builder.received_report.incomes} == {2024, 2025, 2026}


def test_report_only_includes_requested_user(report_repo):
    user_id = uuid.uuid4()
    other_user_id = uuid.uuid4()
    report_repo.seed_expense(user_id, _item(date(2026, 1, 15)))
    report_repo.seed_expense(other_user_id, _item(date(2026, 1, 15)))

    builder = FakeReportBuilder()
    use_case = GenerateFinancialReportUseCase(report_repo, builder)

    use_case.execute(user_id, start_date=date(2026, 1, 1), end_date=date(2026, 12, 31))

    assert len(builder.received_report.expenses) == 1


def test_openpyxl_builder_writes_single_sheet_with_both_types():
    report = FinancialReport(
        expenses=[_item(date(2026, 1, 15))],
        incomes=[_item(date(2026, 1, 15))],
        start_date=date(2024, 1, 1),
        end_date=date(2026, 12, 31),
    )

    content = OpenpyxlReportBuilder().build(report)
    workbook = load_workbook(filename=io.BytesIO(content))

    assert workbook.sheetnames == ["Movimientos"]
    sheet = workbook["Movimientos"]
    assert sheet.max_row == 3
    assert sheet.cell(row=1, column=1).value == "Fecha"
    assert sheet.cell(row=1, column=4).value == "Tipo"

    types_in_report = {sheet.cell(row=row, column=4).value for row in (2, 3)}
    assert types_in_report == {"Gasto", "Ingreso"}
