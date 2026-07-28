from __future__ import annotations

import io
from datetime import date

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.application.use_cases.generate_financial_report import GenerateFinancialReportUseCase
from app.domain.entities.user import User
from app.infrastructure.database.session import get_db
from app.infrastructure.reporting.openpyxl_report_builder import OpenpyxlReportBuilder
from app.infrastructure.repositories.sqlalchemy_report_repository import SqlAlchemyReportRepository

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/financial-summary")
def download_financial_report(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    use_case = GenerateFinancialReportUseCase(SqlAlchemyReportRepository(db), OpenpyxlReportBuilder())
    content = use_case.execute(current_user.id)

    year_to = date.today().year
    year_from = year_to - 2
    filename = f"reporte_financiero_{year_from}_{year_to}.xlsx"

    return StreamingResponse(
        io.BytesIO(content),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
