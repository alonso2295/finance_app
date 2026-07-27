from __future__ import annotations

import uuid

from app.application.exceptions import CategoryNotFoundError
from app.domain.repositories.category_repository import CategoryRepository


class DeleteCategoryUseCase:
    def __init__(self, category_repo: CategoryRepository):
        self._category_repo = category_repo

    def execute(self, user_id: uuid.UUID, category_id: uuid.UUID) -> None:
        category = self._category_repo.get_by_id(category_id)
        if category is None or category.user_id != user_id:
            raise CategoryNotFoundError("Categoría no encontrada")

        self._category_repo.delete(category_id)
