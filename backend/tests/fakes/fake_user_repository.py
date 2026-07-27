from __future__ import annotations

import uuid
from datetime import datetime, timezone

from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository


class FakeUserRepository(UserRepository):
    def __init__(self):
        self._users: dict[uuid.UUID, User] = {}

    def get_by_id(self, user_id: uuid.UUID) -> User | None:
        return self._users.get(user_id)

    def get_by_username(self, username: str) -> User | None:
        return next((u for u in self._users.values() if u.username == username), None)

    def get_by_email(self, email: str) -> User | None:
        return next((u for u in self._users.values() if u.email == email), None)

    def get_by_username_or_email(self, identifier: str) -> User | None:
        return next(
            (u for u in self._users.values() if identifier in (u.username, u.email)), None
        )

    def create(self, username: str, email: str, password_hash: str) -> User:
        now = datetime.now(timezone.utc)
        user = User(
            id=uuid.uuid4(),
            username=username,
            email=email,
            password_hash=password_hash,
            created_at=now,
            updated_at=now,
        )
        self._users[user.id] = user
        return user

    def update_password(self, user_id: uuid.UUID, password_hash: str) -> None:
        user = self._users[user_id]
        user.password_hash = password_hash
