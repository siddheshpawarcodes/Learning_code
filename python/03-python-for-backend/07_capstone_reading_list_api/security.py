"""Password hashing and JWT helpers. Lesson 4 builds these from scratch; here PyJWT does the tokens."""
import hashlib
import hmac
import os
import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional

import jwt  # the PyJWT library

DEV_SECRET = "dev-only-secret-change-me-in-production-0123456789"  # long enough for HS256; NEVER use in production


def secret_key() -> str:
    key = os.environ.get("SECRET_KEY")
    if key:
        return key
    if os.environ.get("APP_ENV") == "production":
        raise RuntimeError("SECRET_KEY must be set when APP_ENV=production")  # fail fast instead of being insecure
    return DEV_SECRET


def hash_password(password: str) -> str:
    iterations = int(os.environ.get("PASSWORD_HASH_ITERATIONS", "600000"))
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)
    return f"pbkdf2_sha256${iterations}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        scheme, iterations, salt_hex, digest_hex = stored.split("$")
        if scheme != "pbkdf2_sha256":
            return False
        candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt_hex), int(iterations))
    except ValueError:
        return False
    return hmac.compare_digest(candidate.hex(), digest_hex)


def create_token(user_id: int, minutes: int = 30) -> str:
    now = datetime.now(timezone.utc)
    claims = {"sub": str(user_id), "iat": now, "exp": now + timedelta(minutes=minutes)}
    return jwt.encode(claims, secret_key(), algorithm="HS256")


def decode_token(token: str) -> Optional[int]:
    """Return the user id for a valid, unexpired token, otherwise None."""
    try:
        claims = jwt.decode(token, secret_key(), algorithms=["HS256"])  # pin the algorithm list
        return int(claims["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None
