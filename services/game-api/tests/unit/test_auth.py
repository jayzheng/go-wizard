"""Unit tests for authentication module."""
import pytest
from datetime import datetime, timedelta
from jose import jwt

from src.auth.security import hash_password, verify_password
from src.auth.jwt import (
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_token,
    JWT_SECRET,
    JWT_ALGORITHM,
)


class TestPasswordHashing:
    """Test password hashing and verification."""

    def test_hash_password_creates_valid_hash(self):
        """Test that hash_password creates a bcrypt hash."""
        password = "TestPassword123!"
        hashed = hash_password(password)

        # Bcrypt hashes start with $2b$
        assert hashed.startswith("$2b$")
        # Hash should be different from original password
        assert hashed != password

    def test_hash_password_different_for_same_input(self):
        """Test that same password produces different hashes (salt)."""
        password = "TestPassword123!"
        hash1 = hash_password(password)
        hash2 = hash_password(password)

        # Due to salt, hashes should be different
        assert hash1 != hash2

    def test_verify_password_correct(self):
        """Test that verify_password accepts correct password."""
        password = "TestPassword123!"
        hashed = hash_password(password)

        assert verify_password(password, hashed) is True

    def test_verify_password_incorrect(self):
        """Test that verify_password rejects incorrect password."""
        password = "TestPassword123!"
        hashed = hash_password(password)

        assert verify_password("WrongPassword", hashed) is False

    def test_verify_password_empty(self):
        """Test that verify_password rejects empty password."""
        password = "TestPassword123!"
        hashed = hash_password(password)

        assert verify_password("", hashed) is False


class TestJWTTokens:
    """Test JWT token generation and validation."""

    def test_create_access_token_valid_structure(self):
        """Test that access token has correct structure."""
        data = {"sub": "user123", "email": "test@example.com"}
        token = create_access_token(data)

        # Decode without verification to check structure
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])

        assert payload["sub"] == "user123"
        assert payload["email"] == "test@example.com"
        assert payload["type"] == "access"
        assert "exp" in payload

    def test_create_access_token_custom_expiry(self):
        """Test access token with custom expiration."""
        data = {"sub": "user123"}
        expires_delta = timedelta(minutes=30)
        token = create_access_token(data, expires_delta=expires_delta)

        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        exp_time = datetime.fromtimestamp(payload["exp"])
        now = datetime.utcnow()

        # Should expire in approximately 30 minutes
        time_diff = (exp_time - now).total_seconds()
        assert 1750 < time_diff < 1850  # 30min ± 50 seconds

    def test_create_refresh_token_valid_structure(self):
        """Test that refresh token has correct structure."""
        data = {"sub": "user123", "email": "test@example.com"}
        token = create_refresh_token(data)

        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])

        assert payload["sub"] == "user123"
        assert payload["email"] == "test@example.com"
        assert payload["type"] == "refresh"
        assert "exp" in payload

    def test_decode_token_valid(self):
        """Test decoding a valid token."""
        data = {"sub": "user123", "email": "test@example.com"}
        token = create_access_token(data)

        payload = decode_token(token)

        assert payload["sub"] == "user123"
        assert payload["email"] == "test@example.com"

    def test_decode_token_invalid(self):
        """Test decoding an invalid token raises exception."""
        from fastapi import HTTPException

        with pytest.raises(HTTPException) as exc_info:
            decode_token("invalid.token.here")

        assert exc_info.value.status_code == 401

    def test_decode_token_expired(self):
        """Test decoding an expired token raises exception."""
        from fastapi import HTTPException

        data = {"sub": "user123"}
        # Create token that expires immediately
        token = create_access_token(data, expires_delta=timedelta(seconds=-1))

        with pytest.raises(HTTPException) as exc_info:
            decode_token(token)

        assert exc_info.value.status_code == 401

    def test_verify_token_correct_type(self):
        """Test verifying token with correct type."""
        data = {"sub": "user123"}
        access_token = create_access_token(data)

        payload = verify_token(access_token, expected_type="access")

        assert payload["sub"] == "user123"
        assert payload["type"] == "access"

    def test_verify_token_wrong_type(self):
        """Test verifying token with wrong type raises exception."""
        from fastapi import HTTPException

        data = {"sub": "user123"}
        access_token = create_access_token(data)

        with pytest.raises(HTTPException) as exc_info:
            verify_token(access_token, expected_type="refresh")

        assert exc_info.value.status_code == 401
        assert "Invalid token type" in str(exc_info.value.detail)

    def test_access_and_refresh_tokens_different_types(self):
        """Test that access and refresh tokens have different types."""
        data = {"sub": "user123"}
        access_token = create_access_token(data)
        refresh_token = create_refresh_token(data)

        access_payload = decode_token(access_token)
        refresh_payload = decode_token(refresh_token)

        assert access_payload["type"] == "access"
        assert refresh_payload["type"] == "refresh"
