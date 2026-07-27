from __future__ import annotations

import uuid

from app.domain.entities.category import Category
from app.domain.repositories.category_repository import CategoryRepository


class ListCategoriesUseCase:
    def __init__(self, category_repo: CategoryRepository):
        self._category_repo = category_repo

    def execute(self, user_id: uuid.UUID) -> list[Category]:
        return self._category_repo.list_by_user(user_id)
