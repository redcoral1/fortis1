import hashlib
import secrets
from datetime import datetime, timedelta
from typing import Optional, Tuple

from jose import JWTError, jwt
from passlib.context import CryptContext
# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy.orm import Session

from app.models import User, RefreshToken, PasswordResetToken
from secretsmanager import get_jwt_secret

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT settings
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7
PASSWORD_RESET_EXPIRE_HOURS = 1


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(user_id: int, role: str, expires_delta: Optional[timedelta] = None) -> Tuple[str, int]:
    """Create a JWT access token.
    
    Returns:
        Tuple of (token, expires_in_seconds)
    """
    jwt_secret = get_jwt_secret()
    if expires_delta is None:
        expires_delta = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    expires_at = datetime.utcnow() + expires_delta
    expires_in = int(expires_delta.total_seconds())
    
    payload = {
        "sub": str(user_id),
        "role": role,
        "exp": expires_at,
        "type": "access",
    }
    
    token = jwt.encode(payload, jwt_secret, algorithm="HS256")
    return token, expires_in


def create_refresh_token() -> str:
    """Generate a secure random refresh token."""
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """Hash a token using SHA-256."""
    return hashlib.sha256(token.encode()).hexdigest()


def create_refresh_token_record(db: Session, user_id: int) -> Tuple[str, datetime]:
    """Create a refresh token record in the database.
    
    Returns:
        Tuple of (raw_token, expires_at)
    """
    raw_token = create_refresh_token()
    token_hash = hash_token(raw_token)
    expires_at = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    
    refresh_token = RefreshToken(
        user_id=user_id,
        token_hash=token_hash,
        expires_at=expires_at,
    )
    db.add(refresh_token)
    db.commit()
    db.refresh(refresh_token)
    
    return raw_token, expires_at


def verify_refresh_token(db: Session, raw_token: str) -> Optional[User]:
    """Verify a refresh token and return the associated user.
    
    Returns:
        User if valid, None otherwise.
    """
    token_hash = hash_token(raw_token)
    
    refresh_token = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash,
        RefreshToken.revoked_at.is_(None),
        RefreshToken.expires_at > datetime.utcnow(),
    ).first()
    
    if not refresh_token:
        return None
    
    return db.query(User).filter(User.id == refresh_token.user_id).first()


def rotate_refresh_token(db: Session, old_raw_token: str) -> Optional[Tuple[str, datetime, int]]:
    """Rotate a refresh token: revoke old and create new.
    
    Returns:
        Tuple of (new_raw_token, expires_at, user_id) if successful, None otherwise.
    """
    old_token_hash = hash_token(old_raw_token)
    
    old_refresh_token = db.query(RefreshToken).filter(
        RefreshToken.token_hash == old_token_hash,
        RefreshToken.revoked_at.is_(None),
        RefreshToken.expires_at > datetime.utcnow(),
    ).first()
    
    if not old_refresh_token:
        return None
    
    # Revoke old token
    old_refresh_token.revoked_at = datetime.utcnow()
    
    # Create new token
    new_raw_token, expires_at = create_refresh_token_record(db, old_refresh_token.user_id)
    
    return new_raw_token, expires_at, old_refresh_token.user_id


def revoke_refresh_token(db: Session, raw_token: str) -> bool:
    """Revoke a refresh token.
    
    Returns:
        True if token was revoked, False if not found.
    """
    token_hash = hash_token(raw_token)
    
    refresh_token = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash,
        RefreshToken.revoked_at.is_(None),
    ).first()
    
    if not refresh_token:
        return False
    
    refresh_token.revoked_at = datetime.utcnow()
    db.commit()
    return True


def revoke_all_user_refresh_tokens(db: Session, user_id: int) -> None:
    """Revoke all refresh tokens for a user."""
    db.query(RefreshToken).filter(
        RefreshToken.user_id == user_id,
        RefreshToken.revoked_at.is_(None),
    ).update({"revoked_at": datetime.utcnow()})
    db.commit()


def decode_access_token(token: str) -> Optional[dict]:
    """Decode and validate a JWT access token.
    
    Returns:
        Payload dict if valid, None otherwise.
    """
    jwt_secret = get_jwt_secret()
    try:
        payload = jwt.decode(token, jwt_secret, algorithms=["HS256"])
        if payload.get("type") != "access":
            return None
        return payload
    except JWTError:
        return None


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    """Get a user by ID."""
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Get a user by email."""
    return db.query(User).filter(User.email == email.lower()).first()


def create_user(db: Session, email: str, password: str, role: str = "user") -> User:
    """Create a new user with hashed password."""
    password_hash = hash_password(password)
    unique_customer_id = secrets.token_urlsafe(16)
    
    user = User(
        email=email.lower(),
        password_hash=password_hash,
        role=role,
        unique_customer_id=unique_customer_id,
        is_sample=False,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def create_password_reset_token(db: Session, user_id: int) -> str:
    """Create a password reset token.
    
    Returns:
        Raw reset token (to be sent to user).
    """
    raw_token = secrets.token_urlsafe(32)
    token_hash = hash_token(raw_token)
    expires_at = datetime.utcnow() + timedelta(hours=PASSWORD_RESET_EXPIRE_HOURS)
    
    reset_token = PasswordResetToken(
        user_id=user_id,
        token_hash=token_hash,
        expires_at=expires_at,
    )
    db.add(reset_token)
    db.commit()
    
    return raw_token


def verify_password_reset_token(db: Session, raw_token: str) -> Optional[User]:
    """Verify a password reset token.
    
    Returns:
        User if valid, None otherwise.
    """
    token_hash = hash_token(raw_token)
    
    reset_token = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == token_hash,
        PasswordResetToken.used_at.is_(None),
        PasswordResetToken.expires_at > datetime.utcnow(),
    ).first()
    
    if not reset_token:
        return None
    
    return db.query(User).filter(User.id == reset_token.user_id).first()


def use_password_reset_token(db: Session, raw_token: str, new_password: str) -> bool:
    """Use a password reset token to set a new password.
    
    Returns:
        True if successful, False if token invalid.
    """
    token_hash = hash_token(raw_token)
    
    reset_token = db.query(PasswordResetToken).filter(
        PasswordResetToken.token_hash == token_hash,
        PasswordResetToken.used_at.is_(None),
        PasswordResetToken.expires_at > datetime.utcnow(),
    ).first()
    
    if not reset_token:
        return False
    
    # Mark token as used
    reset_token.used_at = datetime.utcnow()
    
    # Update user password
    user = db.query(User).filter(User.id == reset_token.user_id).first()
    if user:
        user.password_hash = hash_password(new_password)
        db.commit()
        return True
    
    db.commit()
    return False


def update_last_active(db: Session, user_id: int) -> None:
    """Update the last_active_at timestamp for a user."""
    db.query(User).filter(User.id == user_id).update(
        {"last_active_at": datetime.utcnow()}
    )
    db.commit()
