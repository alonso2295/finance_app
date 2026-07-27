from __future__ import annotations

import uuid
from abc import ABC, abstractmethod

from app.domain.entities.user import User


class UserRepository(ABC):
    @abstractmethod
    def get_by_id(self, user_id: uuid.UUID) -> User | None: ...

    @abstractmethod
    def get_by_username(self, username: str) -> User | None: ...

    @abstractmethod
    def get_by_email(self, email: str) -> User | None: ...

    @abstractmethod
    def get_by_username_or_email(self, identifier: str) -> User | None: ...

    @abstractmethod
    def create(self, username: str, email: str, password_hash: str) -> User: ...

    @abstractmethod
    def update_password(self, user_id: uuid.UUID, password_hash: str) -> None: ...
