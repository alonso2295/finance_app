import uuid
from datetime import date
from decimal import Decimal

import pytest

from app.application.exceptions import InvalidCategoryError, TransactionNotFoundError
from app.application.use_cases.create_transaction import CreateTransactionUseCase
from app.application.use_cases.delete_transaction import DeleteTransactionUseCase
from app.application.use_cases.list_transactions import ListTransactionsUseCase
from app.application.use_cases.update_transaction import UpdateTransactionUseCase
from app.domain.entities.enums import CategoryType
from app.domain.repositories.transaction_repository import TransactionFilters
from tests.fakes.fake_category_repository import FakeCategoryRepository
from tests.fakes.fake_transaction_repository import FakeTransactionRepository


@pytest.fixture
def category_repo():
    return FakeCategoryRepository()


@pytest.fixture
def transaction_repo():
    return FakeTransactionRepository()


def test_create_expense_with_matching_category(category_repo, transaction_repo):
    user_id = uuid.uuid4()
    category = category_repo.create(user_id, "Alimentación", CategoryType.EXPENSE)
    use_case = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE)

    expense = use_case.execute(
        user_id, category.id, Decimal("45.50"), "Supermercado", date(2026, 2, 5)
    )

    assert expense.amount == Decimal("45.50")
    assert expense.financial_month == 2
    assert expense.financial_year == 2026


def test_create_expense_rejects_income_category(category_repo, transaction_repo):
    user_id = uuid.uuid4()
    income_category = category_repo.create(user_id, "Sueldo", CategoryType.INCOME)
    use_case = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE)

    with pytest.raises(InvalidCategoryError):
        use_case.execute(user_id, income_category.id, Decimal("10"), None, date(2026, 2, 5))


def test_create_expense_rejects_category_owned_by_another_user(category_repo, transaction_repo):
    owner_id = uuid.uuid4()
    other_user_id = uuid.uuid4()
    category = category_repo.create(owner_id, "Alimentación", CategoryType.EXPENSE)
    use_case = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE)

    with pytest.raises(InvalidCategoryError):
        use_case.execute(other_user_id, category.id, Decimal("10"), None, date(2026, 2, 5))


def test_update_transaction_rejects_when_not_owned_by_user(category_repo, transaction_repo):
    owner_id = uuid.uuid4()
    other_user_id = uuid.uuid4()
    category = category_repo.create(owner_id, "Alimentación", CategoryType.EXPENSE)
    expense = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE).execute(
        owner_id, category.id, Decimal("10"), None, date(2026, 2, 5)
    )
    use_case = UpdateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE)

    with pytest.raises(TransactionNotFoundError):
        use_case.execute(other_user_id, expense.id, category.id, Decimal("20"), None, date(2026, 2, 6))


def test_update_transaction_recalculates_financial_period(category_repo, transaction_repo):
    user_id = uuid.uuid4()
    category = category_repo.create(user_id, "Alimentación", CategoryType.EXPENSE)
    expense = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE).execute(
        user_id, category.id, Decimal("10"), None, date(2026, 2, 5)
    )
    use_case = UpdateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE)

    updated = use_case.execute(
        user_id, expense.id, category.id, Decimal("20"), None, date(2026, 5, 6)
    )

    assert updated.financial_month == 5
    assert updated.financial_year == 2026


def test_delete_transaction_rejects_when_not_owned_by_user(category_repo, transaction_repo):
    owner_id = uuid.uuid4()
    other_user_id = uuid.uuid4()
    category = category_repo.create(owner_id, "Alimentación", CategoryType.EXPENSE)
    expense = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE).execute(
        owner_id, category.id, Decimal("10"), None, date(2026, 2, 5)
    )
    use_case = DeleteTransactionUseCase(transaction_repo)

    with pytest.raises(TransactionNotFoundError):
        use_case.execute(other_user_id, expense.id)


def test_list_transactions_filters_by_date_range(category_repo, transaction_repo):
    user_id = uuid.uuid4()
    category = category_repo.create(user_id, "Alimentación", CategoryType.EXPENSE)
    create = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE).execute
    create(user_id, category.id, Decimal("10"), "Enero", date(2026, 1, 5))
    create(user_id, category.id, Decimal("20"), "Febrero", date(2026, 2, 5))

    use_case = ListTransactionsUseCase(transaction_repo)
    result = use_case.execute(
        user_id,
        TransactionFilters(start_date=date(2026, 1, 1), end_date=date(2026, 1, 31)),
        page=1,
        page_size=20,
    )

    assert result.total == 1
    assert result.items[0].description == "Enero"


def test_list_transactions_paginates(category_repo, transaction_repo):
    user_id = uuid.uuid4()
    category = category_repo.create(user_id, "Alimentación", CategoryType.EXPENSE)
    create = CreateTransactionUseCase(transaction_repo, category_repo, CategoryType.EXPENSE).execute
    for day in range(1, 26):
        create(user_id, category.id, Decimal("1"), None, date(2026, 1, day))

    use_case = ListTransactionsUseCase(transaction_repo)
    page1 = use_case.execute(user_id, TransactionFilters(), page=1, page_size=20)
    page2 = use_case.execute(user_id, TransactionFilters(), page=2, page_size=20)

    assert page1.total == 25
    assert len(page1.items) == 20
    assert len(page2.items) == 5
