from sqlalchemy.exc import IntegrityError

PG_UNIQUE_VIOLATION = "23505"


def extract_pg_error_details(exc: IntegrityError) -> tuple[str | None, str | None]:
    """Extract the PostgreSQL error details from an IntegrityError."""

    orig = exc.orig
    if orig is None:
        return None, None

    diag = getattr(orig, "diag", None)
    sqlstate = getattr(orig, "sqlstate", None) or getattr(diag, "sqlstate", None)
    constraint_name = (
        getattr(diag, "constraint_name", None) if diag is not None else None
    )

    return sqlstate, constraint_name
