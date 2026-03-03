"""
JWT and bcrypt utilities.

NOTE: passlib is NOT used here because passlib 1.7.4 is incompatible with
bcrypt >= 4.0 — passlib's internal detect_wrap_bug() self-test hashes a
73-byte string which bcrypt 4+ refuses, crashing the whole app on first use.
We use the bcrypt library directly instead.
"""
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import hashlib
import bcrypt
import jwt
from app.core.config import settings

# Number of bcrypt rounds (12 is the recommended production value)
_BCRYPT_ROUNDS = 12


def _prepare_password(password: str) -> bytes:
    """
    Pre-hash the raw password with SHA-256 before passing to bcrypt.
    This means bcrypt always receives a fixed 32-byte digest, so passwords
    of any length are handled safely (bcrypt hard-caps at 72 bytes).
    """
    return hashlib.sha256(password.encode("utf-8")).digest()


class JWTHandler:
    """JWT token handling"""

    @staticmethod
    def create_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """Create JWT token"""
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        return encoded_jwt

    @staticmethod
    def verify_token(token: str) -> Optional[Dict[str, Any]]:
        """Verify JWT token"""
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
            return payload
        except jwt.InvalidTokenError:
            return None


class PasswordHandler:
    """Password hashing and verification using bcrypt directly (no passlib)."""

    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash a password.
        The password is SHA-256 pre-hashed so bcrypt always sees ≤32 bytes,
        bypassing bcrypt's 72-byte limit entirely.
        """
        digest = _prepare_password(password)
        hashed = bcrypt.hashpw(digest, bcrypt.gensalt(rounds=_BCRYPT_ROUNDS))
        return hashed.decode("utf-8")

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """
        Verify a plain-text password against a stored bcrypt hash.
        The same SHA-256 pre-hash is applied before comparison.
        """
        digest = _prepare_password(plain_password)
        return bcrypt.checkpw(digest, hashed_password.encode("utf-8"))
