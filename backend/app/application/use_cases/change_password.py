from __future__ import annotations

import uuid

from app.application.exceptions import InvalidCredentialsError
from app.core.security import hash_password, verify_password
from app.domain.repositories.user_repository import UserRepository


class ChangePasswordUseCase:
    def __init__(self, user_repo: UserRepository):
        self._user_repo = user_repo

    def execute(self, user_id: uuid.UUID, current_password: str, new_password: str) -> None:
        user = self._user_repo.get_by_id(user_id)
        if user is None or not verify_password(current_password, user.password_hash):
            raise InvalidCredentialsError("Current password is incorrect")

        self._user_repo.update_password(user_id, hash_password(new_password))
