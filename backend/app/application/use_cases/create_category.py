from __future__ import annotations

import uuid

from app.domain.entities.category import Category
from app.domain.entities.enums import CategoryType
from app.domain.repositories.category_repository import CategoryRepository


class CreateCategoryUseCase:
    def __init__(self, category_repo: CategoryRepository):
        self._category_repo = category_repo

    def execute(
        self,
        user_id: uuid.UUID,
        name: str,
        type: CategoryType,
        color: str | None,
        icon: str | None,
    ) -> Category:
        return self._category_repo.create(user_id, name, type, color, icon)
