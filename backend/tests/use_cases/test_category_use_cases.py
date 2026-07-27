import uuid

import pytest

from app.application.exceptions import CategoryNotFoundError
from app.application.use_cases.create_category import CreateCategoryUseCase
from app.application.use_cases.delete_category import DeleteCategoryUseCase
from app.application.use_cases.update_category import UpdateCategoryUseCase
from app.domain.entities.enums import CategoryType
from tests.fakes.fake_category_repository import DuplicateCategoryError, FakeCategoryRepository


@pytest.fixture
def category_repo():
    return FakeCategoryRepository()


def test_create_category(category_repo):
    user_id = uuid.uuid4()
    use_case = CreateCategoryUseCase(category_repo)

    category = use_case.execute(user_id, "Mascotas", CategoryType.EXPENSE, "#ff0000", "🐾")

    assert category.name == "Mascotas"
    assert category.type == CategoryType.EXPENSE


def test_create_duplicate_category_name_and_type_is_rejected(category_repo):
    user_id = uuid.uuid4()
    use_case = CreateCategoryUseCase(category_repo)
    use_case.execute(user_id, "Mascotas", CategoryType.EXPENSE, None, None)

    with pytest.raises(DuplicateCategoryError):
        use_case.execute(user_id, "Mascotas", CategoryType.EXPENSE, None, None)


def test_same_name_allowed_across_different_types(category_repo):
    user_id = uuid.uuid4()
    use_case = CreateCategoryUseCase(category_repo)

    use_case.execute(user_id, "Sueldo", CategoryType.INCOME, None, None)
    # should not raise: same name, different type
    use_case.execute(user_id, "Sueldo", CategoryType.EXPENSE, None, None)


def test_update_category_rejects_when_not_owned_by_user(category_repo):
    owner_id = uuid.uuid4()
    other_user_id = uuid.uuid4()
    category = CreateCategoryUseCase(category_repo).execute(
        owner_id, "Mascotas", CategoryType.EXPENSE, None, None
    )
    use_case = UpdateCategoryUseCase(category_repo)

    with pytest.raises(CategoryNotFoundError):
        use_case.execute(other_user_id, category.id, "Hackeado", None, None)


def test_delete_category_rejects_when_not_owned_by_user(category_repo):
    owner_id = uuid.uuid4()
    other_user_id = uuid.uuid4()
    category = CreateCategoryUseCase(category_repo).execute(
        owner_id, "Mascotas", CategoryType.EXPENSE, None, None
    )
    use_case = DeleteCategoryUseCase(category_repo)

    with pytest.raises(CategoryNotFoundError):
        use_case.execute(other_user_id, category.id)


def test_delete_category_not_found(category_repo):
    use_case = DeleteCategoryUseCase(category_repo)

    with pytest.raises(CategoryNotFoundError):
        use_case.execute(uuid.uuid4(), uuid.uuid4())
