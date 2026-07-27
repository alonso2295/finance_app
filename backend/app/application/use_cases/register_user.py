from __future__ import annotations

from app.application.exceptions import EmailAlreadyExistsError, UsernameAlreadyExistsError
from app.core.security import hash_password
from app.domain.entities.category import DEFAULT_EXPENSE_CATEGORIES, DEFAULT_INCOME_CATEGORIES
from app.domain.entities.enums import CategoryType
from app.domain.entities.user import User
from app.domain.repositories.category_repository import CategoryRepository
from app.domain.repositories.user_repository import UserRepository


class RegisterUserUseCase:
    def __init__(self, user_repo: UserRepository, category_repo: CategoryRepository):
        self._user_repo = user_repo
        self._category_repo = category_repo

    def execute(self, username: str, email: str, password: str) -> User:
        if self._user_repo.get_by_username(username) is not None:
            raise UsernameAlreadyExistsError(f"Username '{username}' already exists")
        if self._user_repo.get_by_email(email) is not None:
            raise EmailAlreadyExistsError(f"Email '{email}' already exists")

        user = self._user_repo.create(username, email, hash_password(password))

        self._category_repo.create_many(user.id, DEFAULT_INCOME_CATEGORIES, CategoryType.INCOME)
        self._category_repo.create_many(user.id, DEFAULT_EXPENSE_CATEGORIES, CategoryType.EXPENSE)

        return user
