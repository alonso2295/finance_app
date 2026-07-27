from __future__ import annotations

from app.application.exceptions import InvalidCredentialsError
from app.core.security import verify_password
from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository


class AuthenticateUserUseCase:
    def __init__(self, user_repo: UserRepository):
        self._user_repo = user_repo

    def execute(self, identifier: str, password: str) -> User:
        user = self._user_repo.get_by_username_or_email(identifier)
        if user is None or not verify_password(password, user.password_hash):
            raise InvalidCredentialsError("Invalid username/email or password")
        return user
