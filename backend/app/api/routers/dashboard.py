from __future__ import annotations

from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.api.schemas.dashboard import DashboardResponse
from app.application.use_cases.get_dashboard import GetDashboardUseCase
from app.domain.entities.user import User
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.sqlalchemy_dashboard_repository import (
    SqlAlchemyDashboardRepository,
)

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

DEFAULT_RANGE_MONTHS = 6


def _default_start_date() -> date:
    today = date.today()
    year, month = today.year, today.month
    month -= DEFAULT_RANGE_MONTHS - 1
    while month <= 0:
        month += 12
        year -= 1
    return date(year, month, 1)


@router.get("", response_model=DashboardResponse)
def get_dashboard(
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

    use_case = GetDashboardUseCase(SqlAlchemyDashboardRepository(db))
    data = use_case.execute(current_user.id, start_date, end_date)
    return DashboardResponse(
        summary=data.summary,
        period_summary=data.period_summary,
        expenses_by_category=data.expenses_by_category,
        monthly_evolution=data.monthly_evolution,
        recent_transactions=data.recent_transactions,
        kpis=data.kpis,
    )
