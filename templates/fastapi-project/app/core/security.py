"""Reusable security foundations (hashing, secret-safe utilities)."""

import hashlib
import hmac
import secrets


def generate_token(nbytes: int = 32) -> str:
    """Generate a cryptographically secure URL-safe token."""
    return secrets.token_urlsafe(nbytes)


def hash_password(password: str, salt: str | None = None) -> str:
    """Hash a password using PBKDF2-HMAC-SHA256 with a random salt."""
    actual_salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        actual_salt.encode("utf-8"),
        iterations=600_000,
    ).hex()
    return f"{actual_salt}${digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verify a plaintext password against a stored PBKDF2-HMAC-SHA256 hash."""
    try:
        salt, expected_digest = stored_hash.split("$", maxsplit=1)
    except ValueError:
        return False
    candidate = hash_password(password, salt=salt).split("$", maxsplit=1)[1]
    return hmac.compare_digest(candidate, expected_digest)
