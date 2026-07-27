from app.domain.entities.category import Category
from app.domain.entities.enums import CategoryType
from app.domain.entities.transaction import Transaction
from app.domain.entities.user import User
from app.infrastructure.database.models import CategoryModel, UserModel


def user_to_entity(model: UserModel) -> User:
    return User(
        id=model.id,
        username=model.username,
        email=model.email,
        password_hash=model.password_hash,
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


def category_to_entity(model: CategoryModel) -> Category:
    return Category(
        id=model.id,
        user_id=model.user_id,
        name=model.name,
        type=CategoryType(model.type),
        color=model.color,
        icon=model.icon,
        created_at=model.created_at,
        updated_at=model.updated_at,
    )


def transaction_to_entity(model) -> Transaction:
    return Transaction(
        id=model.id,
        user_id=model.user_id,
        category_id=model.category_id,
        amount=model.amount,
        description=model.description,
        transaction_date=model.transaction_date,
        financial_month=model.financial_month,
        financial_year=model.financial_year,
        created_at=model.created_at,
        updated_at=model.updated_at,
    )
