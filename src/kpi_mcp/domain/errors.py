class DomainError(Exception):
    """Base class for domain errors."""

    default_message = "Domain error occurred"

    def __init__(self, message: str | None = None):
        super().__init__(message or self.default_message)
        self.message = message or self.default_message


class NotFoundError(DomainError):
    """Raised when a requested resource is not found."""

    default_message = "Resource not found"


class ConflictError(DomainError):
    """Raised when a conflict occurs, such as a unique constraint violation."""

    default_message = "Conflict occurred"


class UniqueConstraintViolationError(ConflictError):
    """Raised when a unique constraint is violated."""

    default_message = "Resource already exists"
