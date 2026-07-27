from __future__ import annotations

import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.entities.user import User
from app.domain.repositories.user_repository import UserRepository
from app.infrastructure.database.models import UserModel
from app.infrastructure.repositories.mappers import user_to_entity


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, db: Session):
        self._db = db

    def get_by_id(self, user_id: uuid.UUID) -> User | None:
        model = self._db.get(UserModel, user_id)
        return user_to_entity(model) if model else None

    def get_by_username(self, username: str) -> User | None:
        model = self._db.scalar(select(UserModel).where(UserModel.username == username))
        return user_to_entity(model) if model else None

    def get_by_email(self, email: str) -> User | None:
        model = self._db.scalar(select(UserModel).where(UserModel.email == email))
        return user_to_entity(model) if model else None

    def get_by_username_or_email(self, identifier: str) -> User | None:
        model = self._db.scalar(
            select(UserModel).where(
                (UserModel.username == identifier) | (UserModel.email == identifier)
            )
        )
        return user_to_entity(model) if model else None

    def create(self, username: str, email: str, password_hash: str) -> User:
        model = UserModel(username=username, email=email, password_hash=password_hash)
        self._db.add(model)
        self._db.flush()
        self._db.refresh(model)
        return user_to_entity(model)

    def update_password(self, user_id: uuid.UUID, password_hash: str) -> None:
        model = self._db.get(UserModel, user_id)
        if model is None:
            return
        model.password_hash = password_hash
        self._db.flush()
