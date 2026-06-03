from __future__ import annotations

from authenticationlib.models import User


class InMemoryUserRepository:
    """In-memory adapter for the UserRepository protocol."""

    def __init__(self) -> None:
        self._users: dict[str, User] = {}

    async def get_by_username(self, username: str) -> User | None:
        """Return user by username, or None if not found."""
        for user in self._users.values():
            if user.username == username:
                return user
        return None

    async def get_by_email(self, email: str) -> User | None:
        """Return user by email, or None if not found."""
        for user in self._users.values():
            if user.email == email:
                return user
        return None

    async def save(self, user: User) -> User:
        """Persist a user in memory and return it."""
        self._users[user.id] = user
        return user


class InMemoryTokenRepository:
    """In-memory adapter for the TokenRepository protocol."""

    def __init__(self) -> None:
        self._revoked: set[str] = set()

    async def revoke(self, token_jti: str) -> None:
        """Mark a refresh token as revoked."""
        self._revoked.add(token_jti)

    async def is_revoked(self, token_jti: str) -> bool:
        """Check whether a refresh token has been revoked."""
        return token_jti in self._revoked
