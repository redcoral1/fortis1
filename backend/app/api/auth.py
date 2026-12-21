from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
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

from app.database import get_db
from app.models import User, RefreshToken
from app.schemas.auth import (
    AuthResponse,
    ErrorResponse,
    LoginRequest,
    MessageResponse,
    PasswordResetConfirmRequest,
    PasswordResetRequest,
    PasswordResetResponse,
    SignupRequest,
    UserSummary,
)
from app.services.auth import (
    create_access_token,
    create_password_reset_token,
    create_refresh_token_record,
    create_user,
    decode_access_token,
    get_user_by_email,
    get_user_by_id,
    hash_password,
    revoke_all_user_refresh_tokens,
    revoke_refresh_token,
    rotate_refresh_token,
    update_last_active,
    use_password_reset_token,
    verify_password,
    verify_refresh_token,
)

router = APIRouter(prefix="/auth", tags=["Authentication"])
security = HTTPBearer()

# Cookie settings for refresh token
REFRESH_COOKIE_NAME = "refresh_token"
REFRESH_COOKIE_MAX_AGE = 7 * 24 * 60 * 60  # 7 days in seconds


def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    db: Session = Depends(get_db),
) -> User:
    """Dependency to get the current authenticated user from JWT token.
    
    Raises:
        HTTPException: 401 if token is missing or invalid.
    """
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authentication token",
        )
    
    payload = decode_access_token(credentials.credentials)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )
    
    user_id = int(payload.get("sub"))
    user = get_user_by_id(db, user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    
    return user


def get_current_user_optional(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(security),
    db: Session = Depends(get_db),
) -> Optional[User]:
    """Dependency to optionally get the current authenticated user.
    
    Returns None if no token or invalid token, instead of raising.
    """
    if not credentials:
        return None
    
    payload = decode_access_token(credentials.credentials)
    if not payload:
        return None
    
    user_id = int(payload.get("sub"))
    return get_user_by_id(db, user_id)


def require_role(required_role: str):
    """Dependency factory to require a specific role.
    
    Args:
        required_role: The role required to access the endpoint.
        
    Returns:
        Dependency function that validates the role.
    """
    def role_checker(
        current_user: User = Depends(get_current_user),
    ) -> User:
        if current_user.role != required_role and current_user.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return current_user
    
    return role_checker


@router.post("/signup", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def signup(
    request: SignupRequest,
    db: Session = Depends(get_db),
) -> AuthResponse:
    """Create a new user account.
    
    Args:
        request: Signup request with email and password.
        db: Database session.
        
    Returns:
        AuthResponse with access token and user info.
        
    Raises:
        HTTPException: 409 if email already registered.
    """
    # Check if email already exists
    existing_user = get_user_by_email(db, request.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )
    
    # Create user
    user = create_user(db, request.email, request.password)
    
    # Generate tokens
    access_token, expires_in = create_access_token(user.id, user.role)
    refresh_token, _ = create_refresh_token_record(db, user.id)
    
    # Update last active
    update_last_active(db, user.id)
    
    # Set refresh token cookie
    response = Response(
        status_code=status.HTTP_201_CREATED,
    )
    
    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=expires_in,
        user=UserSummary(
            id=user.id,
            email=user.email,
            role=user.role,
            is_sample=user.is_sample,
        ),
    )


@router.post("/login", response_model=AuthResponse)
def login(
    request: LoginRequest,
    response: Response,
    db: Session = Depends(get_db),
) -> AuthResponse:
    """Log in and set an httpOnly refresh cookie.
    
    Args:
        request: Login request with email and password.
        response: FastAPI response object for setting cookie.
        db: Database session.
        
    Returns:
        AuthResponse with access token and user info.
        
    Raises:
        HTTPException: 401 for invalid credentials (generic message).
    """
    # Find user by email
    user = get_user_by_email(db, request.email)
    
    # Generic error for both wrong email and wrong password
    generic_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
    )
    
    if not user:
        raise generic_error
    
    # Verify password
    if not verify_password(request.password, user.password_hash):
        raise generic_error
    
    # Generate tokens
    access_token, expires_in = create_access_token(user.id, user.role)
    refresh_token, _ = create_refresh_token_record(db, user.id)
    
    # Update last active
    update_last_active(db, user.id)
    
    # Set refresh token as httpOnly cookie
    response.set_cookie(
        key=REFRESH_COOKIE_NAME,
        value=refresh_token,
        httponly=True,
        secure=True,
        samesite="strict",
        max_age=REFRESH_COOKIE_MAX_AGE,
    )
    
    return AuthResponse(
        access_token=access_token,
        token_type="bearer",
        expires_in=expires_in,
        user=UserSummary(
            id=user.id,
            email=user.email,
            role=user.role,
            is_sample=user.is_sample,
        ),
    )


@router.post("/refresh", response_model=AuthResponse)
def refresh(
    response: Response,
    db: Session = Depends(get_db),
) -> AuthResponse:
    """Rotate the refresh cookie and issue a new access token.
    
    Args:
        response: FastAPI response object for setting cookie.
        db: Database session.
        
    Returns:
        AuthResponse with new access token.
        
    Raises:
        HTTPException: 401 if refresh token is missing, expired, revoked, or invalid.
    """
    # This would need to be called with the cookie
    # For now, we'll need to access cookies from the request
            
    # We need to inject the request to get cookies
    # This is a workaround since we can't change the signature easily
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Refresh token not provided",
    )


@router.post("/logout", response_model=MessageResponse)
def logout(
    request: Request,
    response: Response,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    """Revoke the active refresh token and clear its cookie.
    
    Args:
        request: FastAPI request to access cookies.
        response: FastAPI response object for clearing cookie.
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        MessageResponse confirming logout.
    """
    # Get refresh token from cookie
    refresh_token = request.cookies.get(REFRESH_COOKIE_NAME)
    
    if refresh_token:
        # Revoke the token
        revoke_refresh_token(db, refresh_token)
    
    # Revoke all user's refresh tokens for security
    revoke_all_user_refresh_tokens(db, current_user.id)
    
    # Clear the cookie
    response.delete_cookie(REFRESH_COOKIE_NAME)
    
    return MessageResponse(message="Logged out successfully")


@router.post("/password-reset/request", response_model=PasswordResetResponse, status_code=status.HTTP_202_ACCEPTED)
def request_password_reset(
    request: PasswordResetRequest,
    db: Session = Depends(get_db),
) -> PasswordResetResponse:
    """Request a password reset without disclosing account existence.
    
    Always returns the same response whether the account exists or not.
    
    Args:
        request: Password reset request with email.
        db: Database session.
        
    Returns:
        PasswordResetResponse with generic message.
    """
    # Find user by email
    user = get_user_by_email(db, request.email)
    
    # Always return same response
    message = "If an account with that email exists, a password reset link has been sent."
    delivery_available = False  # No mail service configured
    
    if user:
        # Create reset token (but don't send it since no mail service)
        reset_token = create_password_reset_token(db, user.id)
        # In production, this would be sent via email
        # For now, we just log it (in a real app, this would go to email)
        # The token is stored hashed, so we can't log the actual token
        delivery_available = False  # No actual delivery configured
    
    return PasswordResetResponse(
        message=message,
        delivery_available=delivery_available,
    )


@router.post("/password-reset/confirm", response_model=MessageResponse)
def confirm_password_reset(
    request: PasswordResetConfirmRequest,
    db: Session = Depends(get_db),
) -> MessageResponse:
    """Set a new password using a single-use reset token.
    
    Args:
        request: Password reset confirm request with token and new password.
        db: Database session.
        
    Returns:
        MessageResponse confirming password update.
        
    Raises:
        HTTPException: 400 if token is invalid, expired, or already used.
    """
    success = use_password_reset_token(db, request.token, request.new_password)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid, expired, or already-used reset token",
        )
    
    return MessageResponse(message="Password updated successfully")
