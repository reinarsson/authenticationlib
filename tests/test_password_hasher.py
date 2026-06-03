from __future__ import annotations

from authenticationlib import PasswordHasher


class TestPasswordHasher:
    def setup_method(self):
        self.hasher = PasswordHasher()

    def test_hash_returns_string(self):
        result = self.hasher.hash("password123")
        assert isinstance(result, str)
        assert result != "password123"

    def test_hash_produces_different_hashes(self):
        h1 = self.hasher.hash("password123")
        h2 = self.hasher.hash("password123")
        assert h1 != h2  # bcrypt uses random salt

    def test_verify_correct_password(self):
        hashed = self.hasher.hash("password123")
        assert self.hasher.verify("password123", hashed) is True

    def test_verify_wrong_password(self):
        hashed = self.hasher.hash("password123")
        assert self.hasher.verify("wrong", hashed) is False
