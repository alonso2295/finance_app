from __future__ import annotations

import uuid

from app.application.exceptions import CategoryNotFoundError
from app.domain.entities.category import Category
from app.domain.repositories.category_repository import CategoryRepository


class UpdateCategoryUseCase:
    def __init__(self, category_repo: CategoryRepository):
        self._category_repo = category_repo

    def execute(
        self,
        user_id: uuid.UUID,
        category_id: uuid.UUID,
        name: str,
        color: str | None,
        icon: str | None,
    ) -> Category:
        category = self._category_repo.get_by_id(category_id)
        if category is None or category.user_id != user_id:
            raise CategoryNotFoundError("Categoría no encontrada")

        return self._category_repo.update(category_id, name, color, icon)
