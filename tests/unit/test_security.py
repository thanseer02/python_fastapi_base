"""Unit tests for security helpers."""

from app.core.security import generate_token, hash_password, verify_password


def test_password_hash_and_verify() -> None:
    hashed = hash_password("s3cr3t-pass")
    assert "$" in hashed
    assert verify_password("s3cr3t-pass", hashed) is True
    assert verify_password("wrong-pass", hashed) is False


def test_generate_token_is_unique() -> None:
    assert generate_token() != generate_token()
