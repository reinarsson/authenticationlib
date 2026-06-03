from __future__ import annotations

from typing import Protocol

from authenticationlib.models import User


class UserRepository(Protocol):
    """Port for persisting and retrieving users."""

    async def get_by_username(self, username: str) -> User | None:
        """Return user by username, or None if not found."""
        ...

    async def get_by_email(self, email: str) -> User | None:
        """Return user by email, or None if not found."""
        ...

    async def save(self, user: User) -> User:
        """Persist a user and return it."""
        ...


class TokenRepository(Protocol):
    """Port for tracking revoked refresh tokens."""

    async def revoke(self, token_jti: str) -> None:
        """Mark a refresh token as revoked."""
        ...

    async def is_revoked(self, token_jti: str) -> bool:
        """Check whether a refresh token has been revoked."""
        ...
