from __future__ import annotations

import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.entities.category import Category
from app.domain.entities.enums import CategoryType
from app.domain.repositories.category_repository import CategoryRepository
from app.infrastructure.database.models import CategoryModel
from app.infrastructure.repositories.mappers import category_to_entity


class SqlAlchemyCategoryRepository(CategoryRepository):
    def __init__(self, db: Session):
        self._db = db

    def create(
        self,
        user_id: uuid.UUID,
        name: str,
        type: CategoryType,
        color: str | None = None,
        icon: str | None = None,
    ) -> Category:
        model = CategoryModel(
            user_id=user_id, name=name, type=type.value, color=color, icon=icon
        )
        self._db.add(model)
        self._db.flush()
        self._db.refresh(model)
        return category_to_entity(model)

    def create_many(
        self, user_id: uuid.UUID, names: list[str], type: CategoryType
    ) -> None:
        models = [
            CategoryModel(user_id=user_id, name=name, type=type.value) for name in names
        ]
        self._db.add_all(models)
        self._db.flush()

    def list_by_user(self, user_id: uuid.UUID) -> list[Category]:
        models = self._db.scalars(
            select(CategoryModel).where(CategoryModel.user_id == user_id)
        ).all()
        return [category_to_entity(m) for m in models]

    def get_by_id(self, category_id: uuid.UUID) -> Category | None:
        model = self._db.get(CategoryModel, category_id)
        return category_to_entity(model) if model else None

    def update(
        self,
        category_id: uuid.UUID,
        name: str,
        color: str | None,
        icon: str | None,
    ) -> Category:
        model = self._db.get(CategoryModel, category_id)
        model.name = name
        model.color = color
        model.icon = icon
        self._db.flush()
        self._db.refresh(model)
        return category_to_entity(model)

    def delete(self, category_id: uuid.UUID) -> None:
        model = self._db.get(CategoryModel, category_id)
        if model is not None:
            self._db.delete(model)
            self._db.flush()
