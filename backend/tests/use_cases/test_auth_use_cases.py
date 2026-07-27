import pytest

from app.application.exceptions import (
    EmailAlreadyExistsError,
    InvalidCredentialsError,
    UsernameAlreadyExistsError,
)
from app.application.use_cases.authenticate_user import AuthenticateUserUseCase
from app.application.use_cases.change_password import ChangePasswordUseCase
from app.application.use_cases.register_user import RegisterUserUseCase
from app.core.security import verify_password
from app.domain.entities.category import DEFAULT_EXPENSE_CATEGORIES, DEFAULT_INCOME_CATEGORIES
from tests.fakes.fake_category_repository import FakeCategoryRepository
from tests.fakes.fake_user_repository import FakeUserRepository


@pytest.fixture
def user_repo():
    return FakeUserRepository()


@pytest.fixture
def category_repo():
    return FakeCategoryRepository()


def test_register_user_creates_user_with_hashed_password(user_repo, category_repo):
    use_case = RegisterUserUseCase(user_repo, category_repo)

    user = use_case.execute("jane", "jane@example.com", "S3curePass!")

    assert user.username == "jane"
    assert user.password_hash != "S3curePass!"
    assert verify_password("S3curePass!", user.password_hash)


def test_register_user_seeds_default_categories(user_repo, category_repo):
    use_case = RegisterUserUseCase(user_repo, category_repo)

    user = use_case.execute("jane", "jane@example.com", "S3curePass!")

    categories = category_repo.list_by_user(user.id)
    assert len(categories) == len(DEFAULT_INCOME_CATEGORIES) + len(DEFAULT_EXPENSE_CATEGORIES)
    names = {c.name for c in categories}
    assert "Sueldo" in names
    assert "Alimentación" in names


def test_register_user_rejects_duplicate_username(user_repo, category_repo):
    use_case = RegisterUserUseCase(user_repo, category_repo)
    use_case.execute("jane", "jane@example.com", "S3curePass!")

    with pytest.raises(UsernameAlreadyExistsError):
        use_case.execute("jane", "other@example.com", "S3curePass!")


def test_register_user_rejects_duplicate_email(user_repo, category_repo):
    use_case = RegisterUserUseCase(user_repo, category_repo)
    use_case.execute("jane", "jane@example.com", "S3curePass!")

    with pytest.raises(EmailAlreadyExistsError):
        use_case.execute("other", "jane@example.com", "S3curePass!")


def test_authenticate_user_accepts_username_or_email(user_repo, category_repo):
    RegisterUserUseCase(user_repo, category_repo).execute("jane", "jane@example.com", "S3curePass!")
    use_case = AuthenticateUserUseCase(user_repo)

    by_username = use_case.execute("jane", "S3curePass!")
    by_email = use_case.execute("jane@example.com", "S3curePass!")

    assert by_username.id == by_email.id


def test_authenticate_user_rejects_wrong_password(user_repo, category_repo):
    RegisterUserUseCase(user_repo, category_repo).execute("jane", "jane@example.com", "S3curePass!")
    use_case = AuthenticateUserUseCase(user_repo)

    with pytest.raises(InvalidCredentialsError):
        use_case.execute("jane", "wrong-password")


def test_authenticate_user_rejects_unknown_identifier(user_repo):
    use_case = AuthenticateUserUseCase(user_repo)

    with pytest.raises(InvalidCredentialsError):
        use_case.execute("nobody", "whatever")


def test_change_password_updates_hash(user_repo, category_repo):
    user = RegisterUserUseCase(user_repo, category_repo).execute("jane", "jane@example.com", "OldPass123!")
    use_case = ChangePasswordUseCase(user_repo)

    use_case.execute(user.id, "OldPass123!", "NewPass456!")

    updated = user_repo.get_by_id(user.id)
    assert verify_password("NewPass456!", updated.password_hash)
    assert not verify_password("OldPass123!", updated.password_hash)


def test_change_password_rejects_wrong_current_password(user_repo, category_repo):
    user = RegisterUserUseCase(user_repo, category_repo).execute("jane", "jane@example.com", "OldPass123!")
    use_case = ChangePasswordUseCase(user_repo)

    with pytest.raises(InvalidCredentialsError):
        use_case.execute(user.id, "wrong-password", "NewPass456!")
