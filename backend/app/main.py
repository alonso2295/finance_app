from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers import auth, categories, dashboard, health, reports
from app.api.routers.transactions import build_transaction_router
from app.core.config import settings
from app.domain.entities.enums import CategoryType
from app.infrastructure.database.models import ExpenseModel, IncomeModel

app = FastAPI(title="Finance Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(dashboard.router)
app.include_router(reports.router)
app.include_router(
    build_transaction_router("/expenses", "expenses", ExpenseModel, CategoryType.EXPENSE)
)
app.include_router(
    build_transaction_router("/incomes", "incomes", IncomeModel, CategoryType.INCOME)
)
