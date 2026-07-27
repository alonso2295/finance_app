from __future__ import annotations

import uuid
from datetime import datetime, timezone

from app.domain.entities.category import Category
from app.domain.entities.enums import CategoryType
from app.domain.repositories.category_repository import CategoryRepository


class DuplicateCategoryError(Exception):
    """Mirrors the unique constraint (user_id, name, type) enforced by the DB."""


class FakeCategoryRepository(CategoryRepository):
    def __init__(self):
        self._categories: dict[uuid.UUID, Category] = {}

    def create(
        self,
        user_id: uuid.UUID,
        name: str,
        type: CategoryType,
        color: str | None = None,
        icon: str | None = None,
    ) -> Category:
        if any(
            c.user_id == user_id and c.name == name and c.type == type
            for c in self._categories.values()
        ):
            raise DuplicateCategoryError()

        now = datetime.now(timezone.utc)
        category = Category(
            id=uuid.uuid4(),
            user_id=user_id,
            name=name,
            type=type,
            color=color,
            icon=icon,
            created_at=now,
            updated_at=now,
        )
        self._categories[category.id] = category
        return category

    def create_many(self, user_id: uuid.UUID, names: list[str], type: CategoryType) -> None:
        for name in names:
            self.create(user_id, name, type)

    def list_by_user(self, user_id: uuid.UUID) -> list[Category]:
        return [c for c in self._categories.values() if c.user_id == user_id]

    def get_by_id(self, category_id: uuid.UUID) -> Category | None:
        return self._categories.get(category_id)

    def update(
        self, category_id: uuid.UUID, name: str, color: str | None, icon: str | None
    ) -> Category:
        category = self._categories[category_id]
        if any(
            c.id != category_id
            and c.user_id == category.user_id
            and c.name == name
            and c.type == category.type
            for c in self._categories.values()
        ):
            raise DuplicateCategoryError()
        category.name = name
        category.color = color
        category.icon = icon
        return category

    def delete(self, category_id: uuid.UUID) -> None:
        self._categories.pop(category_id, None)
