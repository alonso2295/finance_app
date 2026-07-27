from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.api.schemas.category import (
    CategoryCreateRequest,
    CategoryResponse,
    CategoryUpdateRequest,
)
from app.application.exceptions import CategoryNotFoundError
from app.application.use_cases.create_category import CreateCategoryUseCase
from app.application.use_cases.delete_category import DeleteCategoryUseCase
from app.application.use_cases.list_categories import ListCategoriesUseCase
from app.application.use_cases.update_category import UpdateCategoryUseCase
from app.domain.entities.user import User
from app.infrastructure.database.session import get_db
from app.infrastructure.repositories.sqlalchemy_category_repository import (
    SqlAlchemyCategoryRepository,
)

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryResponse])
def list_categories(
    current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    use_case = ListCategoriesUseCase(SqlAlchemyCategoryRepository(db))
    return use_case.execute(current_user.id)


@router.post("", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(
    payload: CategoryCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    use_case = CreateCategoryUseCase(SqlAlchemyCategoryRepository(db))
    try:
        category = use_case.execute(
            current_user.id, payload.name, payload.type, payload.color, payload.icon
        )
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe una categoría con ese nombre y tipo",
        )

    return category


@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: uuid.UUID,
    payload: CategoryUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    use_case = UpdateCategoryUseCase(SqlAlchemyCategoryRepository(db))
    try:
        category = use_case.execute(
            current_user.id, category_id, payload.name, payload.color, payload.icon
        )
        db.commit()
    except CategoryNotFoundError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe una categoría con ese nombre y tipo",
        )

    return category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(
    category_id: uuid.UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    use_case = DeleteCategoryUseCase(SqlAlchemyCategoryRepository(db))
    try:
        use_case.execute(current_user.id, category_id)
        db.commit()
    except CategoryNotFoundError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada")
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No se puede eliminar: la categoría tiene movimientos asociados",
        )
