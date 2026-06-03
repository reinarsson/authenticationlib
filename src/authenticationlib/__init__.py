"""Authentication library with JWT-based auth, bcrypt password hashing, and pluggable repositories."""

from __future__ import annotations

from authenticationlib.in_memory import InMemoryTokenRepository, InMemoryUserRepository
from authenticationlib.interfaces import TokenRepository, UserRepository
from authenticationlib.jwt_handler import JwtHandler
from authenticationlib.models import TokenPair, User
from authenticationlib.password_hasher import PasswordHasher
from authenticationlib.service import AuthService

__all__ = [
    "AuthService",
    "InMemoryTokenRepository",
    "InMemoryUserRepository",
    "JwtHandler",
    "PasswordHasher",
    "TokenPair",
    "TokenRepository",
    "User",
    "UserRepository",
]
