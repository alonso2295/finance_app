import uuid
from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, Date, ForeignKey, Integer, Numeric, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.domain.entities.enums import CategoryType
from app.infrastructure.database.mixins import TimestampedMixin
from app.infrastructure.database.session import Base


class UserModel(TimestampedMixin, Base):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    categories: Mapped[list["CategoryModel"]] = relationship(back_populates="user")
    incomes: Mapped[list["IncomeModel"]] = relationship(back_populates="user")
    expenses: Mapped[list["ExpenseModel"]] = relationship(back_populates="user")


class CategoryModel(TimestampedMixin, Base):
    __tablename__ = "categories"
    __table_args__ = (
        UniqueConstraint("user_id", "name", "type", name="uq_category_user_name_type"),
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    type: Mapped[CategoryType] = mapped_column(
        String(10), index=True, nullable=False
    )
    color: Mapped[str | None] = mapped_column(String(20), nullable=True)
    icon: Mapped[str | None] = mapped_column(String(50), nullable=True)

    user: Mapped["UserModel"] = relationship(back_populates="categories")
    incomes: Mapped[list["IncomeModel"]] = relationship(back_populates="category")
    expenses: Mapped[list["ExpenseModel"]] = relationship(back_populates="category")


class IncomeModel(TimestampedMixin, Base):
    __tablename__ = "incomes"
    __table_args__ = (CheckConstraint("amount > 0", name="ck_income_amount_positive"),)

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    category_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("categories.id", ondelete="RESTRICT"), index=True, nullable=False
    )
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    transaction_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    financial_month: Mapped[int] = mapped_column(Integer, index=True, nullable=False)
    financial_year: Mapped[int] = mapped_column(Integer, index=True, nullable=False)

    user: Mapped["UserModel"] = relationship(back_populates="incomes")
    category: Mapped["CategoryModel"] = relationship(back_populates="incomes")


class ExpenseModel(TimestampedMixin, Base):
    __tablename__ = "expenses"
    __table_args__ = (CheckConstraint("amount > 0", name="ck_expense_amount_positive"),)

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    category_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("categories.id", ondelete="RESTRICT"), index=True, nullable=False
    )
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    transaction_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    financial_month: Mapped[int] = mapped_column(Integer, index=True, nullable=False)
    financial_year: Mapped[int] = mapped_column(Integer, index=True, nullable=False)

    user: Mapped["UserModel"] = relationship(back_populates="expenses")
    category: Mapped["CategoryModel"] = relationship(back_populates="expenses")
