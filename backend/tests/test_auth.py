import pytest
from datetime import datetime, timedelta
from fastapi.testclient import TestClient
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

from app.database import SessionLocal, Base, engine
from app.models import User, RefreshToken, PasswordResetToken, Consent
from app.services.auth import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    hash_token,
    decode_access_token,
    create_user,
    get_user_by_email,
    get_user_by_id,
    create_password_reset_token,
    verify_password_reset_token,
    use_password_reset_token,
    rotate_refresh_token,
    revoke_refresh_token,
)


@pytest.fixture
def db_session():
    """Create a database session for tests."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def sample_user(db_session: Session):
    """Create a sample user for testing."""
    user = User(
        email="auth.test@example.com",
        password_hash=hash_password("TestPassword123!"),
        role="user",
        unique_customer_id="auth_test_customer_123",
        is_sample=False,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def admin_user(db_session: Session):
    """Create an admin user for testing."""
    user = User(
        email="auth.admin@example.com",
        password_hash=hash_password("AdminPassword123!"),
        role="admin",
        unique_customer_id="auth_admin_customer_123",
        is_sample=False,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def auth_headers(sample_user: User):
    """Create authentication headers for a sample user."""
    token, _ = create_access_token(sample_user.id, sample_user.role)
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def admin_auth_headers(admin_user: User):
    """Create authentication headers for an admin user."""
    token, _ = create_access_token(admin_user.id, admin_user.role)
    return {"Authorization": f"Bearer {token}"}


class TestPasswordHashing:
    """Test password hashing functionality."""
    
    def test_hash_password_creates_different_hash(self):
        """Password hashing creates a unique hash."""
        password = "TestPassword123!"
        hash1 = hash_password(password)
        hash2 = hash_password(password)
        assert hash1 != hash2
        assert hash1.startswith("$2b$")
    
    def test_verify_password_correct(self):
        """Password verification succeeds with correct password."""
        password = "TestPassword123!"
        hashed = hash_password(password)
        assert verify_password(password, hashed) is True
    
    def test_verify_password_incorrect(self):
        """Password verification fails with incorrect password."""
        password = "TestPassword123!"
        hashed = hash_password(password)
        assert verify_password("WrongPassword123!", hashed) is False


class TestAccessToken:
    """Test JWT access token functionality."""
    
    def test_create_access_token(self, sample_user: User):
        """Access token is created successfully."""
        token, expires_in = create_access_token(sample_user.id, sample_user.role)
        assert token is not None
        assert isinstance(token, str)
        assert expires_in > 0
    
    def test_decode_access_token_valid(self, sample_user: User):
        """Valid access token is decoded successfully."""
        token, _ = create_access_token(sample_user.id, sample_user.role)
        payload = decode_access_token(token)
        assert payload is not None
        assert int(payload.get("sub")) == sample_user.id
        assert payload.get("role") == sample_user.role
        assert payload.get("type") == "access"
    
    def test_decode_access_token_invalid(self):
        """Invalid access token returns None."""
        payload = decode_access_token("invalid.token.here")
        assert payload is None
    
    def test_decode_access_token_expired(self, sample_user: User):
        """Expired access token returns None."""
        from datetime import timedelta
        # Create token that expires immediately
        token, _ = create_access_token(
            sample_user.id, 
            sample_user.role, 
            expires_delta=timedelta(seconds=-1)
        )
        # Token should be expired
        payload = decode_access_token(token)
        assert payload is None


class TestRefreshToken:
    """Test refresh token functionality."""
    
    def test_create_refresh_token(self):
        """Refresh token is created with correct format."""
        token = create_refresh_token()
        assert token is not None
        assert isinstance(token, str)
        assert len(token) >= 32
    
    def test_hash_token(self):
        """Token hashing produces consistent SHA-256 hash."""
        token = "test_token_value"
        hash1 = hash_token(token)
        hash2 = hash_token(token)
        assert hash1 == hash2
        assert len(hash1) == 64  # SHA-256 hex digest length
    
    def test_rotate_refresh_token(self, db_session: Session, sample_user: User):
        """Refresh token rotation creates new token and revokes old."""
        # Create initial refresh token
        raw_token = create_refresh_token()
        token_hash = hash_token(raw_token)
        expires_at = datetime.utcnow() + timedelta(days=7)
        
        refresh_token = RefreshToken(
            user_id=sample_user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(refresh_token)
        db_session.commit()
        db_session.refresh(refresh_token)
        
        # Rotate the token
        result = rotate_refresh_token(db_session, raw_token)
        
        assert result is not None
        new_token, new_expires, user_id = result
        assert new_token != raw_token
        assert user_id == sample_user.id
        
        # Verify old token is revoked
        db_session.refresh(refresh_token)
        assert refresh_token.revoked_at is not None
    
    def test_rotate_refresh_token_invalid(self, db_session: Session):
        """Rotation fails with invalid token."""
        result = rotate_refresh_token(db_session, "invalid_token")
        assert result is None
    
    def test_revoke_refresh_token(self, db_session: Session, sample_user: User):
        """Refresh token can be revoked."""
        raw_token = create_refresh_token()
        token_hash = hash_token(raw_token)
        expires_at = datetime.utcnow() + timedelta(days=7)
        
        refresh_token = RefreshToken(
            user_id=sample_user.id,
            token_hash=token_hash,
            expires_at=expires_at,
        )
        db_session.add(refresh_token)
        db_session.commit()
        
        # Revoke the token
        result = revoke_refresh_token(db_session, raw_token)
        assert result is True
        
        # Verify it's revoked
        db_session.refresh(refresh_token)
        assert refresh_token.revoked_at is not None


class TestUserManagement:
    """Test user management functionality."""
    
    def test_create_user(self, db_session: Session):
        """User is created with hashed password."""
        email = "new.user@test.example.com"
        password = "NewUserPassword123!"
        
        user = create_user(db_session, email, password)
        
        assert user.id is not None
        assert user.email == email.lower()
        assert user.role == "user"
        assert user.is_sample is False
        assert verify_password(password, user.password_hash) is True
        assert user.unique_customer_id is not None
    
    def test_get_user_by_email(self, db_session: Session, sample_user: User):
        """User can be retrieved by email."""
        found = get_user_by_email(db_session, sample_user.email)
        assert found is not None
        assert found.id == sample_user.id
    
    def test_get_user_by_email_not_found(self, db_session: Session):
        """None returned for non-existent email."""
        found = get_user_by_email(db_session, "nonexistent@test.example.com")
        assert found is None
    
    def test_get_user_by_id(self, db_session: Session, sample_user: User):
        """User can be retrieved by ID."""
        found = get_user_by_id(db_session, sample_user.id)
        assert found is not None
        assert found.email == sample_user.email
    
    def test_get_user_by_id_not_found(self, db_session: Session):
        """None returned for non-existent ID."""
        found = get_user_by_id(db_session, 999999)
        assert found is None


class TestPasswordReset:
    """Test password reset functionality."""
    
    def test_create_password_reset_token(self, db_session: Session, sample_user: User):
        """Password reset token is created."""
        raw_token = create_password_reset_token(db_session, sample_user.id)
        
        assert raw_token is not None
        assert len(raw_token) >= 32
        
        # Verify token is stored hashed
        token_hash = hash_token(raw_token)
        stored = db_session.query(PasswordResetToken).filter(
            PasswordResetToken.token_hash == token_hash
        ).first()
        assert stored is not None
        assert stored.user_id == sample_user.id
        assert stored.used_at is None
    
    def test_verify_password_reset_token(self, db_session: Session, sample_user: User):
        """Password reset token can be verified."""
        raw_token = create_password_reset_token(db_session, sample_user.id)
        
        user = verify_password_reset_token(db_session, raw_token)
        assert user is not None
        assert user.id == sample_user.id
    
    def test_verify_password_reset_token_invalid(self, db_session: Session):
        """Invalid reset token returns None."""
        user = verify_password_reset_token(db_session, "invalid_token")
        assert user is None
    
    def test_use_password_reset_token(self, db_session: Session, sample_user: User):
        """Password reset token updates password."""
        raw_token = create_password_reset_token(db_session, sample_user.id)
        new_password = "NewPassword456!"
        
        result = use_password_reset_token(db_session, raw_token, new_password)
        assert result is True
        
        # Verify password was changed
        db_session.refresh(sample_user)
        assert verify_password(new_password, sample_user.password_hash) is True
        
        # Verify token is marked as used
        token_hash = hash_token(raw_token)
        stored = db_session.query(PasswordResetToken).filter(
            PasswordResetToken.token_hash == token_hash
        ).first()
        assert stored.used_at is not None
    
    def test_use_password_reset_token_twice_fails(self, db_session: Session, sample_user: User):
        """Using reset token twice fails."""
        raw_token = create_password_reset_token(db_session, sample_user.id)
        
        # First use succeeds
        result1 = use_password_reset_token(db_session, raw_token, "NewPassword1!")
        assert result1 is True
        
        # Second use fails
        result2 = use_password_reset_token(db_session, raw_token, "NewPassword2!")
        assert result2 is False


class TestAuthEndpoints:
    """Test authentication API endpoints."""
    
    @pytest.fixture
    def client(self):
        """Create test client."""
        from app.main import app
        return TestClient(app)
    
    def test_signup_endpoint(self, client: TestClient):
        """Signup endpoint creates user and returns token."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": "endpoint.test@example.com",
                "password": "EndpointTest123!",
            },
        )
        assert response.status_code == 201
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
        assert data["user"]["email"] == "endpoint.test@example.com"
    
    def test_signup_duplicate_email(self, client: TestClient, sample_user: User):
        """Signup rejects duplicate email."""
        response = client.post(
            "/api/auth/signup",
            json={
                "email": sample_user.email,
                "password": "AnotherPassword123!",
            },
        )
        assert response.status_code == 409
    
    def test_login_success(self, client: TestClient, db_session: Session):
        """Login succeeds with valid credentials."""
        # Create user first
        user = User(
            email="login.test@example.com",
            password_hash=hash_password("LoginTest123!"),
            role="user",
            unique_customer_id="login_test_customer",
            is_sample=False,
        )
        db_session.add(user)
        db_session.commit()
        
        response = client.post(
            "/api/auth/login",
            json={
                "email": "login.test@example.com",
                "password": "LoginTest123!",
            },
        )
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["user"]["email"] == "login.test@example.com"
    
    def test_login_invalid_credentials(self, client: TestClient):
        """Login fails with invalid credentials."""
        response = client.post(
            "/api/auth/login",
            json={
                "email": "nonexistent@example.com",
                "password": "WrongPassword123!",
            },
        )
        assert response.status_code == 401
    
    def test_password_reset_request(self, client: TestClient):
        """Password reset request returns generic response."""
        response = client.post(
            "/api/auth/password-reset/request",
            json={"email": "any@example.com"},
        )
        assert response.status_code == 202
        data = response.json()
        assert "message" in data
        assert "delivery_available" in data
    
    def test_protected_endpoint_without_token(self, client: TestClient):
        """Protected endpoint returns 401 without token."""
        response = client.get("/api/consent")
        assert response.status_code == 401
    
    def test_protected_endpoint_with_valid_token(self, client: TestClient, sample_user: User):
        """Protected endpoint succeeds with valid token."""
        token, _ = create_access_token(sample_user.id, sample_user.role)
        headers = {"Authorization": f"Bearer {token}"}
        
        response = client.get("/api/consent", headers=headers)
        assert response.status_code == 200
