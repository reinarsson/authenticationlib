from __future__ import annotations

import pytest

from authenticationlib import (
    AuthService,
    InMemoryTokenRepository,
    InMemoryUserRepository,
    JwtHandler,
    PasswordHasher,
)

SECRET = "test-secret-key"


@pytest.fixture
def auth_service():
    return AuthService(
        user_repository=InMemoryUserRepository(),
        token_repository=InMemoryTokenRepository(),
        password_hasher=PasswordHasher(),
        jwt_handler=JwtHandler(secret_key=SECRET),
    )


class TestRegister:
    async def test_register_success(self, auth_service):
        user = await auth_service.register("alice", "alice@example.com", "pass123")
        assert user.username == "alice"
        assert user.email == "alice@example.com"
        assert user.id

    async def test_register_duplicate_username(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        with pytest.raises(ValueError, match="Username already taken"):
            await auth_service.register("alice", "other@example.com", "pass456")

    async def test_register_duplicate_email(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        with pytest.raises(ValueError, match="Email already registered"):
            await auth_service.register("bob", "alice@example.com", "pass456")


class TestLogin:
    async def test_login_success(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        tokens = await auth_service.login("alice", "pass123")
        assert tokens.access_token
        assert tokens.refresh_token
        assert tokens.token_type == "bearer"

    async def test_login_wrong_password(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        with pytest.raises(ValueError, match="Invalid username or password"):
            await auth_service.login("alice", "wrong")

    async def test_login_nonexistent_user(self, auth_service):
        with pytest.raises(ValueError, match="Invalid username or password"):
            await auth_service.login("ghost", "pass123")


class TestLogout:
    async def test_logout_success(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        tokens = await auth_service.login("alice", "pass123")
        await auth_service.logout(tokens.refresh_token)

    async def test_logout_invalid_token(self, auth_service):
        with pytest.raises(ValueError, match="Invalid token"):
            await auth_service.logout("garbage")

    async def test_logout_prevents_refresh(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        tokens = await auth_service.login("alice", "pass123")
        await auth_service.logout(tokens.refresh_token)
        with pytest.raises(ValueError, match="revoked"):
            await auth_service.refresh(tokens.refresh_token)


class TestRefresh:
    async def test_refresh_success(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        tokens = await auth_service.login("alice", "pass123")
        new_tokens = await auth_service.refresh(tokens.refresh_token)
        assert new_tokens.access_token
        assert new_tokens.refresh_token != tokens.refresh_token

    async def test_refresh_with_access_token_fails(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        tokens = await auth_service.login("alice", "pass123")
        with pytest.raises(ValueError, match="Invalid token type"):
            await auth_service.refresh(tokens.access_token)

    async def test_refresh_revokes_old_token(self, auth_service):
        await auth_service.register("alice", "alice@example.com", "pass123")
        tokens = await auth_service.login("alice", "pass123")
        await auth_service.refresh(tokens.refresh_token)
        with pytest.raises(ValueError, match="revoked"):
            await auth_service.refresh(tokens.refresh_token)

    async def test_refresh_invalid_token(self, auth_service):
        with pytest.raises(ValueError, match="Invalid token"):
            await auth_service.refresh("garbage")
