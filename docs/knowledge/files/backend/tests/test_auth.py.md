---
type: Source File
title: backend/tests/test_auth.py
description: Tests authentication service functions and HTTP endpoints for password hashing, access and refresh tokens, user management, and password resets.
resource: backend/tests/test_auth.py
tags:
- python
- tests
role: Tests
language: python
lines: 432
symbols: 41
source_sha256: d0847af08460da1f8959ae0d41752b84014da6962bb9c31fe8e74516dd0fdae2
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Tests authentication service functions and HTTP endpoints for password hashing, access and refresh tokens, user management, and password resets.

# Functions and classes

### `db_session` — function · line 43

```
def db_session()
```

Provides a SQLAlchemy session from SessionLocal to a test and closes it afterward.

### `sample_user` — function · line 53

```
def sample_user(db_session: Session)
```

Creates and returns a committed regular test user with a hashed password and a unique customer ID.

### `admin_user` — function · line 69

```
def admin_user(db_session: Session)
```

Creates and returns a committed admin test user with a hashed password and a unique customer ID.

### `auth_headers` — function · line 85

```
def auth_headers(sample_user: User)
```

Creates and returns a Bearer access-token header for the sample user.

### `admin_auth_headers` — function · line 92

```
def admin_auth_headers(admin_user: User)
```

Creates and returns a Bearer access-token header for the admin user.

### `TestPasswordHashing` — class · line 98

```
class TestPasswordHashing
```

Groups tests of password hashing and verification.

#### `TestPasswordHashing.test_hash_password_creates_different_hash` — method · line 101

```
def test_hash_password_creates_different_hash(self)
```

Hashes the same password twice and asserts the resulting bcrypt-format hashes differ.

#### `TestPasswordHashing.test_verify_password_correct` — method · line 109

```
def test_verify_password_correct(self)
```

Hashes a password and asserts verification succeeds for that password and hash.

#### `TestPasswordHashing.test_verify_password_incorrect` — method · line 115

```
def test_verify_password_incorrect(self)
```

Hashes a password and asserts verification fails for a different password.

### `TestAccessToken` — class · line 122

```
class TestAccessToken
```

Groups tests of access-token creation and decoding.

#### `TestAccessToken.test_create_access_token` — method · line 125

```
def test_create_access_token(self, sample_user: User)
```

Creates a token for the sample user's ID and role and asserts the token is a string with a positive expiry duration.

#### `TestAccessToken.test_decode_access_token_valid` — method · line 132

```
def test_decode_access_token_valid(self, sample_user: User)
```

Creates and decodes an access token for the sample user and checks its subject, role, and access type.

#### `TestAccessToken.test_decode_access_token_invalid` — method · line 141

```
def test_decode_access_token_invalid(self)
```

Passes a malformed token to the decoder and asserts it returns None.

#### `TestAccessToken.test_decode_access_token_expired` — method · line 146

```
def test_decode_access_token_expired(self, sample_user: User)
```

Creates an already expired token for the sample user and asserts decoding returns None.

### `TestRefreshToken` — class · line 160

```
class TestRefreshToken
```

Groups tests of refresh-token generation, hashing, rotation, and revocation.

#### `TestRefreshToken.test_create_refresh_token` — method · line 163

```
def test_create_refresh_token(self)
```

Creates a refresh token and asserts it is a string at least 32 characters long.

#### `TestRefreshToken.test_hash_token` — method · line 170

```
def test_hash_token(self)
```

Hashes a token value twice and asserts the SHA-256 hex digests match and are 64 characters long.

#### `TestRefreshToken.test_rotate_refresh_token` — method · line 178

```
def test_rotate_refresh_token(self, db_session: Session, sample_user: User)
```

Tests rotation of a refresh token using the inputs and assertions defined by the test.

#### `TestRefreshToken.test_rotate_refresh_token_invalid` — method · line 206

```
def test_rotate_refresh_token_invalid(self, db_session: Session)
```

Tests that rotation handles an invalid refresh token as asserted by the test.

#### `TestRefreshToken.test_revoke_refresh_token` — method · line 211

```
def test_revoke_refresh_token(self, db_session: Session, sample_user: User)
```

Tests revocation of a refresh token using the inputs and assertions defined by the test.

### `TestUserManagement` — class · line 234

```
class TestUserManagement
```

Groups tests of user creation and lookup by email or ID.

#### `TestUserManagement.test_create_user` — method · line 237

```
def test_create_user(self, db_session: Session)
```

Tests creating a user through the authentication service and asserts the result as specified by the test.

#### `TestUserManagement.test_get_user_by_email` — method · line 251

```
def test_get_user_by_email(self, db_session: Session, sample_user: User)
```

Tests retrieving a user by email and asserts the result as specified by the test.

#### `TestUserManagement.test_get_user_by_email_not_found` — method · line 257

```
def test_get_user_by_email_not_found(self, db_session: Session)
```

Tests lookup by an email with no matching user and asserts the not-found result.

#### `TestUserManagement.test_get_user_by_id` — method · line 262

```
def test_get_user_by_id(self, db_session: Session, sample_user: User)
```

Tests retrieving a user by ID and asserts the result as specified by the test.

#### `TestUserManagement.test_get_user_by_id_not_found` — method · line 268

```
def test_get_user_by_id_not_found(self, db_session: Session)
```

Tests lookup by an ID with no matching user and asserts the not-found result.

### `TestPasswordReset` — class · line 274

```
class TestPasswordReset
```

Groups tests of password-reset token creation, verification, and use.

#### `TestPasswordReset.test_create_password_reset_token` — method · line 277

```
def test_create_password_reset_token(self, db_session: Session, sample_user: User)
```

Tests creation of a password-reset token for a user and asserts the result as specified by the test.

#### `TestPasswordReset.test_verify_password_reset_token` — method · line 293

```
def test_verify_password_reset_token(self, db_session: Session, sample_user: User)
```

Tests verification of a valid password-reset token and asserts the result as specified by the test.

#### `TestPasswordReset.test_verify_password_reset_token_invalid` — method · line 301

```
def test_verify_password_reset_token_invalid(self, db_session: Session)
```

Tests verification of an invalid password-reset token and asserts the invalid-token result.

#### `TestPasswordReset.test_use_password_reset_token` — method · line 306

```
def test_use_password_reset_token(self, db_session: Session, sample_user: User)
```

Tests using a password-reset token and asserts the resulting password-reset behavior.

#### `TestPasswordReset.test_use_password_reset_token_twice_fails` — method · line 325

```
def test_use_password_reset_token_twice_fails(self, db_session: Session, sample_user: User)
```

Tests that using the same password-reset token a second time fails.

### `TestAuthEndpoints` — class · line 338

```
class TestAuthEndpoints
```

Groups HTTP tests for signup, login, password-reset requests, and protected routes.

#### `TestAuthEndpoints.client` — method · line 342

```
def client(self)
```

Provides a TestClient for making requests to the application in the endpoint tests.

#### `TestAuthEndpoints.test_signup_endpoint` — method · line 347

```
def test_signup_endpoint(self, client: TestClient)
```

Posts signup data to the auth endpoint and asserts the response as specified by the test.

#### `TestAuthEndpoints.test_signup_duplicate_email` — method · line 362

```
def test_signup_duplicate_email(self, client: TestClient, sample_user: User)
```

Posts signup data for an already registered email and asserts duplicate signup is rejected.

#### `TestAuthEndpoints.test_login_success` — method · line 373

```
def test_login_success(self, client: TestClient, db_session: Session)
```

Posts valid login credentials and asserts successful authentication.

#### `TestAuthEndpoints.test_login_invalid_credentials` — method · line 398

```
def test_login_invalid_credentials(self, client: TestClient)
```

Posts invalid login credentials and asserts authentication is rejected.

#### `TestAuthEndpoints.test_password_reset_request` — method · line 409

```
def test_password_reset_request(self, client: TestClient)
```

Posts a password-reset request and asserts the endpoint response as specified by the test.

#### `TestAuthEndpoints.test_protected_endpoint_without_token` — method · line 420

```
def test_protected_endpoint_without_token(self, client: TestClient)
```

Requests a protected endpoint without an access token and asserts access is rejected.

#### `TestAuthEndpoints.test_protected_endpoint_with_valid_token` — method · line 425

```
def test_protected_endpoint_with_valid_token(self, client: TestClient, sample_user: User)
```

Protected endpoint succeeds with valid token.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)

Libraries: `pytest`, `datetime`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
