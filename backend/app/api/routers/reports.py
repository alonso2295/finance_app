from __future__ import annotations

import io
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.application.use_cases.generate_financial_report import GenerateFinancialReportUseCase
from app.domain.entities.user import User
from app.infrastructure.database.session import get_db
from app.infrastructure.reporting.openpyxl_report_builder import OpenpyxlReportBuilder
from app.infrastructure.repositories.sqlalchemy_report_repository import SqlAlchemyReportRepository

router = APIRouter(prefix="/reports", tags=["reports"])


def _default_start_date() -> date:
    return date.today().replace(day=1)


@router.get("/financial-summary")
def download_financial_report(
    start_date: date = Query(default_factory=_default_start_date),
    end_date: date = Query(default_factory=date.today),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if end_date < start_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La fecha fin no puede ser anterior a la fecha de inicio",
        )

    use_case = GenerateFinancialReportUseCase(SqlAlchemyReportRepository(db), OpenpyxlReportBuilder())
    content = use_case.execute(current_user.id, start_date, end_date)

    filename = f"reporte_financiero_{start_date.isoformat()}_{end_date.isoformat()}.xlsx"

    return StreamingResponse(
        io.BytesIO(content),
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
