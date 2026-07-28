from __future__ import annotations

import io

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.worksheet.worksheet import Worksheet

from app.domain.entities.report import FinancialReport, ReportLineItem
from app.domain.repositories.report_repository import ReportBuilder

HEADERS = ["Fecha", "Mes financiero", "Año financiero", "Tipo", "Categoría", "Descripción", "Monto"]
AMOUNT_COLUMN = len(HEADERS)


class OpenpyxlReportBuilder(ReportBuilder):
    def build(self, report: FinancialReport) -> bytes:
        rows = [(item, "Gasto") for item in report.expenses] + [(item, "Ingreso") for item in report.incomes]
        rows.sort(key=lambda row: row[0].transaction_date, reverse=True)

        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Movimientos"
        self._write_sheet(sheet, rows)

        buffer = io.BytesIO()
        workbook.save(buffer)
        return buffer.getvalue()

    def _write_sheet(self, sheet: Worksheet, rows: list[tuple[ReportLineItem, str]]) -> None:
        sheet.append(HEADERS)
        for cell in sheet[1]:
            cell.font = Font(bold=True)

        for item, type_label in rows:
            sheet.append(
                [
                    item.transaction_date,
                    item.financial_month,
                    item.financial_year,
                    type_label,
                    item.category_name,
                    item.description,
                    item.amount,
                ]
            )
            sheet.cell(row=sheet.max_row, column=AMOUNT_COLUMN).number_format = "#,##0.00"

        for column_cells in sheet.columns:
            max_length = max((len(str(cell.value)) for cell in column_cells if cell.value is not None), default=0)
            sheet.column_dimensions[column_cells[0].column_letter].width = max(max_length + 2, 12)
