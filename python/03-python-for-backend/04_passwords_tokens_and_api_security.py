"""
PYTHON FOR BACKEND 4: passwords, tokens and API security (standard library only)

Run it:   python3 04_passwords_tokens_and_api_security.py

Here you build, from scratch, the three security pieces every real backend needs, so the
libraries you will use in production (PyJWT, passlib/argon2, FastAPI's security helpers) stop
being magic. In real projects, USE those libraries. Never invent your own crypto for production.

AUTHENTICATION vs AUTHORIZATION
  authentication  "WHO are you?"           password check, token check      -> HTTP 401
  authorization   "WHAT may you do?"       roles, ownership of a record     -> HTTP 403 (or 404)

1. PASSWORDS: never store them, never use a fast hash.
   Store a salted, deliberately SLOW hash. Fast hashes (plain SHA-256) let an attacker who steals
   your database try billions of guesses a second. A unique random salt per user makes equal
   passwords produce different hashes. Compare with hmac.compare_digest (constant time).
   Modern choices: argon2, bcrypt, scrypt. PBKDF2 (used here) is in the standard library.

2. TOKENS (JWT): after login the server gives the client a signed token; the client sends it back
   as `Authorization: Bearer <token>`. Three base64url parts: header.payload.signature.
   The payload is only SIGNED, NOT ENCRYPTED: anyone can read it, so never put secrets in it.
   The signature proves nobody changed it. Always: check the signature, pin the allowed algorithm
   (the "alg: none" attack), and check the expiry (`exp`).

3. RATE LIMITING: slows brute-force logins and abusive clients. A token bucket is the classic way.

OTHER BASICS (not coded here, but you must know them)
  - SQL injection: parameterised queries only (lesson 2).     - HTTPS everywhere, never plain HTTP.
  - Secrets (keys, DB passwords) live in environment variables / a secrets manager, never in Git.
  - CORS controls which WEBSITES' browser scripts may call your API. Allow named origins, not "*".
  - Error messages must not leak: say "Incorrect email or password", never "no such user".
  - Return 404 (not 403) for other users' records so you do not confirm they exist.
  - Validate all input at the edge; keep dependencies updated (`pip-audit`); log, but never log secrets.
"""
import base64
import hashlib
import hmac
import json
import secrets
import time
from typing import Callable, Dict, Optional


# ---- 1. passwords -----------------------------------------------------------------------
def hash_password(password: str, iterations: int = 600_000) -> str:
    salt = secrets.token_bytes(16)  # unique per user
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)
    return f"pbkdf2_sha256${iterations}${salt.hex()}${digest.hex()}"  # everything needed to verify later


def verify_password(password: str, stored: str) -> bool:
    try:
        scheme, iterations, salt_hex, digest_hex = stored.split("$")
        if scheme != "pbkdf2_sha256":
            return False
        candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt_hex), int(iterations))
    except ValueError:
        return False  # a malformed stored value is "no match", never a crash
    return hmac.compare_digest(candidate.hex(), digest_hex)


def passwords() -> None:
    first = hash_password("correct horse battery", iterations=1_000)  # low count: keeps this lesson fast
    second = hash_password("correct horse battery", iterations=1_000)
    assert first != second  # the salt makes every hash different, even for the same password
    assert "correct horse" not in first  # the password itself is not stored anywhere
    assert verify_password("correct horse battery", first)
    assert not verify_password("Correct horse battery", first)
    assert not verify_password("anything", "garbage") and not verify_password("x", "a$b$c$d")
    assert hashlib.sha256(b"hunter2").hexdigest() == hashlib.sha256(b"hunter2").hexdigest()  # plain hash: same
    # every time, so one precomputed table cracks every user at once. That is why we salt.
    start = time.perf_counter()
    hash_password("x", iterations=200_000)
    assert time.perf_counter() - start > 0.005  # slowness is the feature: it taxes every guess


# ---- 2. tokens --------------------------------------------------------------------------
def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_decode(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def sign(signing_input: str, key: str) -> str:
    return b64url(hmac.new(key.encode(), signing_input.encode(), hashlib.sha256).digest())


def encode_jwt(claims: Dict[str, object], key: str, lifetime_seconds: int = 1800, now: Optional[float] = None) -> str:
    issued = time.time() if now is None else now
    payload = dict(claims, iat=int(issued), exp=int(issued + lifetime_seconds))
    header = b64url(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    body = b64url(json.dumps(payload, separators=(",", ":")).encode())
    return f"{header}.{body}.{sign(header + '.' + body, key)}"


def decode_jwt(token: str, key: str, now: Optional[float] = None) -> Optional[Dict[str, object]]:
    """Return the claims if the token is valid, otherwise None. Never raises on bad input."""
    try:
        header_part, body_part, signature = token.split(".")
        header = json.loads(b64url_decode(header_part))
        if header.get("alg") != "HS256":  # pin the algorithm: refuse "none" and anything else
            return None
        if not hmac.compare_digest(sign(header_part + "." + body_part, key), signature):
            return None  # tampered with, or signed with a different key
        claims = json.loads(b64url_decode(body_part))
        if (time.time() if now is None else now) >= claims["exp"]:
            return None  # expired
        return claims  # type: ignore[no-any-return]
    except (ValueError, KeyError, TypeError):  # wrong number of parts, bad base64/JSON, missing exp
        return None


def tokens() -> None:
    key = "a-long-random-secret-from-the-environment"
    token = encode_jwt({"sub": "42", "role": "user"}, key, now=1_000_000)
    claims = decode_jwt(token, key, now=1_000_100)
    assert claims is not None and claims["sub"] == "42" and claims["exp"] == 1_001_800

    assert decode_jwt(token, "the-wrong-key", now=1_000_100) is None  # wrong key
    assert decode_jwt(token, key, now=1_001_800) is None  # expired (exp is exclusive)

    header_part, body_part, signature = token.split(".")
    forged_body = b64url(json.dumps({"sub": "1", "role": "admin", "exp": 9_999_999_999}).encode())
    assert decode_jwt(f"{header_part}.{forged_body}.{signature}", key, now=1_000_100) is None  # edited payload

    none_header = b64url(json.dumps({"alg": "none", "typ": "JWT"}).encode())
    assert decode_jwt(f"{none_header}.{forged_body}.", key, now=1_000_100) is None  # the "alg: none" attack
    assert decode_jwt("not.a.token", key) is None and decode_jwt("", key) is None

    assert json.loads(b64url_decode(body_part))["sub"] == "42"  # SIGNED, NOT SECRET: anyone can read this


# ---- 3. authorization and rate limiting ---------------------------------------------------
PERMISSIONS = {"user": {"read_own"}, "admin": {"read_own", "read_all", "delete_user"}}


def allowed(role: str, action: str) -> bool:
    return action in PERMISSIONS.get(role, set())  # unknown role: nothing allowed (default deny)


class TokenBucket:
    """Allows `capacity` requests at once, refilling at `rate` per second. The clock is injectable
    so tests can control time instead of sleeping."""

    def __init__(self, capacity: int, rate: float, clock: Callable[[], float] = time.monotonic) -> None:
        self.capacity, self.rate, self.clock = capacity, rate, clock
        self.tokens, self.last = float(capacity), clock()

    def allow(self) -> bool:
        now = self.clock()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False  # an API answers this with HTTP 429 Too Many Requests


def authorization_and_limits() -> None:
    assert allowed("admin", "delete_user") and not allowed("user", "delete_user")
    assert not allowed("stranger", "read_own") and not allowed("user", "launch_rockets")

    fake_time = [0.0]
    bucket = TokenBucket(capacity=3, rate=1.0, clock=lambda: fake_time[0])
    assert [bucket.allow() for _ in range(4)] == [True, True, True, False]  # burst of 3, then blocked
    fake_time[0] += 2.0  # two seconds later: two tokens refilled
    assert [bucket.allow() for _ in range(3)] == [True, True, False]


EXERCISES = """
1. Add a `needs_rehash(stored, target_iterations)` helper, so you can upgrade old hashes at login.
2. Add an `nbf` ("not before") claim check to decode_jwt, with tests for early and on-time tokens.
3. Build refresh tokens: a short-lived access token (5 min) plus a long-lived, revocable one.
4. Limit logins to 5 per minute PER IP ADDRESS using a dict of TokenBuckets. What leaks memory?
5. Replace the PBKDF2 code with argon2-cffi or bcrypt (pip install) and keep the old verifier for
   existing users, rehashing them on their next login.
"""


def main() -> None:
    for section in (passwords, tokens, authorization_and_limits):
        section()
        print(f"  ok  {section.__name__}")
    print("OK")


if __name__ == "__main__":
    main()
