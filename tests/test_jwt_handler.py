from __future__ import annotations

import pytest

from authenticationlib import JwtHandler


class TestJwtHandler:
    def setup_method(self):
        self.jwt = JwtHandler(secret_key="test-secret", access_token_expire_minutes=30)

    def test_create_access_token(self):
        token = self.jwt.create_access_token(subject="user-123")
        assert isinstance(token, str)

    def test_create_refresh_token(self):
        token = self.jwt.create_refresh_token(subject="user-123")
        assert isinstance(token, str)

    def test_decode_access_token(self):
        token = self.jwt.create_access_token(subject="user-123")
        payload = self.jwt.decode_token(token)
        assert payload["sub"] == "user-123"
        assert payload["type"] == "access"
        assert "jti" in payload

    def test_decode_refresh_token(self):
        token = self.jwt.create_refresh_token(subject="user-123")
        payload = self.jwt.decode_token(token)
        assert payload["sub"] == "user-123"
        assert payload["type"] == "refresh"
        assert "jti" in payload

    def test_decode_invalid_token_raises(self):
        with pytest.raises(ValueError, match="Invalid token"):
            self.jwt.decode_token("garbage.token.here")

    def test_decode_wrong_secret_raises(self):
        token = self.jwt.create_access_token(subject="user-123")
        other_jwt = JwtHandler(secret_key="other-secret")
        with pytest.raises(ValueError, match="Invalid token"):
            other_jwt.decode_token(token)

    def test_tokens_have_unique_jti(self):
        t1 = self.jwt.create_access_token(subject="user-123")
        t2 = self.jwt.create_access_token(subject="user-123")
        p1 = self.jwt.decode_token(t1)
        p2 = self.jwt.decode_token(t2)
        assert p1["jti"] != p2["jti"]
