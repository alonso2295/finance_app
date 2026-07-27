from __future__ import annotations

from datetime import date

from fastapi import APIRouter, Depends, Query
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


@router.get("", response_model=DashboardResponse)
def get_dashboard(
    financial_month: int = Query(default_factory=lambda: date.today().month, ge=1, le=12),
    financial_year: int = Query(default_factory=lambda: date.today().year, ge=2000, le=2100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    use_case = GetDashboardUseCase(SqlAlchemyDashboardRepository(db))
    data = use_case.execute(current_user.id, financial_month, financial_year)
    return DashboardResponse(
        summary=data.summary,
        expenses_by_category=data.expenses_by_category,
        monthly_evolution=data.monthly_evolution,
        recent_transactions=data.recent_transactions,
    )
