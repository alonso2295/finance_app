class ApplicationError(Exception):
    """Base class for application-level errors."""


class UsernameAlreadyExistsError(ApplicationError):
    pass


class EmailAlreadyExistsError(ApplicationError):
    pass


class InvalidCredentialsError(ApplicationError):
    pass


class CategoryNotFoundError(ApplicationError):
    pass


class CategoryAlreadyExistsError(ApplicationError):
    pass


class CategoryHasTransactionsError(ApplicationError):
    pass


class InvalidCategoryError(ApplicationError):
    """Raised when a category doesn't exist, isn't owned by the user,
    or doesn't match the expected type (income/expense)."""

    pass


class TransactionNotFoundError(ApplicationError):
    pass
