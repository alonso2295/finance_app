from __future__ import annotations

import uuid
from abc import ABC, abstractmethod

from app.domain.entities.category import Category
from app.domain.entities.enums import CategoryType


class CategoryRepository(ABC):
    @abstractmethod
    def create(
        self,
        user_id: uuid.UUID,
        name: str,
        type: CategoryType,
        color: str | None = None,
        icon: str | None = None,
    ) -> Category: ...

    @abstractmethod
    def create_many(
        self, user_id: uuid.UUID, names: list[str], type: CategoryType
    ) -> None: ...

    @abstractmethod
    def list_by_user(self, user_id: uuid.UUID) -> list[Category]: ...

    @abstractmethod
    def get_by_id(self, category_id: uuid.UUID) -> Category | None: ...

    @abstractmethod
    def update(
        self,
        category_id: uuid.UUID,
        name: str,
        color: str | None,
        icon: str | None,
    ) -> Category: ...

    @abstractmethod
    def delete(self, category_id: uuid.UUID) -> None: ...
