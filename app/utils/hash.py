"""Password hashing utilities (direct bcrypt, no passlib)."""
import hashlib
import bcrypt

_BCRYPT_ROUNDS = 12


def _prepare_password(password: str) -> bytes:
    """SHA-256 pre-hash so bcrypt always receives ≤32 bytes."""
    return hashlib.sha256(password.encode("utf-8")).digest()


def hash_password(password: str) -> str:
    """Hash a password using bcrypt (with SHA-256 pre-hashing)."""
    digest = _prepare_password(password)
    return bcrypt.hashpw(digest, bcrypt.gensalt(rounds=_BCRYPT_ROUNDS)).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain-text password against a stored bcrypt hash."""
    digest = _prepare_password(plain_password)
    return bcrypt.checkpw(digest, hashed_password.encode("utf-8"))
