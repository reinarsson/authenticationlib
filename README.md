# authenticationlib

A modular, framework-agnostic authentication library with JWT tokens, bcrypt password hashing, and pluggable repository interfaces.

## Installation

```bash
pip install -e .
```

## Usage

```python
from authenticationlib import (
    AuthService,
    InMemoryTokenRepository,
    InMemoryUserRepository,
    JwtHandler,
    PasswordHasher,
)

auth = AuthService(
    user_repository=InMemoryUserRepository(),
    token_repository=InMemoryTokenRepository(),
    password_hasher=PasswordHasher(),
    jwt_handler=JwtHandler(secret_key="your-secret-key"),
)

user = await auth.register("alice", "alice@example.com", "SecurePass123")
tokens = await auth.login("alice", "SecurePass123")
new_tokens = await auth.refresh(tokens.refresh_token)
await auth.logout(new_tokens.refresh_token)
```

## Components

| Component | Description |
|-----------|-------------|
| `AuthService` | Register, login, logout, refresh with token rotation |
| `User` | Pydantic model with id, username, email, hashed_password |
| `TokenPair` | Pydantic model with access_token, refresh_token, token_type |
| `JwtHandler` | JWT creation and validation via python-jose |
| `PasswordHasher` | bcrypt password hashing and verification |
| `UserRepository` | Protocol — implement for your own storage backend |
| `TokenRepository` | Protocol — implement for your own storage backend |
| `InMemoryUserRepository` | Built-in in-memory user store |
| `InMemoryTokenRepository` | Built-in in-memory token revocation store |

## Custom repositories

Implement the `UserRepository` and `TokenRepository` protocols to use your own storage:

```python
from authenticationlib import UserRepository, TokenRepository, User

class PostgresUserRepository:
    async def get_by_username(self, username: str) -> User | None: ...
    async def get_by_email(self, email: str) -> User | None: ...
    async def save(self, user: User) -> User: ...

class RedisTokenRepository:
    async def revoke(self, token_jti: str) -> None: ...
    async def is_revoked(self, token_jti: str) -> bool: ...
```

## Token flow

- **Login** returns an `access_token` (30 min) and a `refresh_token` (7 days)
- **Refresh** issues a new token pair and revokes the old refresh token
- **Logout** revokes the refresh token; using it afterwards raises `ValueError`

## JwtHandler options

| Parameter | Default | Description |
|-----------|---------|-------------|
| `secret_key` | *(required)* | JWT signing secret |
| `algorithm` | `HS256` | Signing algorithm |
| `access_token_expire_minutes` | `30` | Access token lifetime |
| `refresh_token_expire_minutes` | `10080` | Refresh token lifetime (7 days) |

## Tests

```bash
pytest                                                      # all tests
pytest -k "test_name"                                       # single test
pytest --cov=src/authenticationlib --cov-fail-under=80      # with coverage gate
```

## GitHub Actions

The **CI** workflow (`ci.yml`) runs on every push and pull request:

- Tests against Python 3.11 and 3.12
- Enforces 80% coverage threshold
- Lints with flake8
