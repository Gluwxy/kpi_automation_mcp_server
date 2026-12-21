from kpi_mcp.domain.models import User


def make_user(
    *,
    user_name: str = "Ana",
    email: str = "ana.morales@example.com",
    password_hash: str = "hashed_secret",
    fullname: str | None = "Ana Morales",
) -> User:
    """Build an unsaved User with valid defaults; override only what the test cares about."""

    return User(
        user_name=user_name,
        email=email,
        password_hash=password_hash,
        fullname=fullname,
    )
