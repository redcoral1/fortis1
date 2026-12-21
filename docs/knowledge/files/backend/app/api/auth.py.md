---
type: Source File
title: backend/app/api/auth.py
description: This file defines authentication endpoints and dependencies for user identity, role checks, token sessions, and password recovery.
resource: backend/app/api/auth.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 381
symbols: 9
source_sha256: a327f10e2244a52f000114ec3f54fbcd5c9e08ca124c09f3e19d167327a55c63
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

This file defines authentication endpoints and dependencies for user identity, role checks, token sessions, and password recovery.

# Functions and classes

### `get_current_user` — function · line 63

```
def get_current_user(credentials: Optional[HTTPAuthorizationCredentials]=Depends(security), db: Session=Depends(get_db)) -> User
```

This dependency decodes the bearer access token, loads its user from the database, and raises HTTP 401 when authentication fails.

### `get_current_user_optional` — function · line 97

```
def get_current_user_optional(credentials: Optional[HTTPAuthorizationCredentials]=Depends(security), db: Session=Depends(get_db)) -> Optional[User]
```

This dependency returns the user identified by a valid bearer access token, or `None` when credentials are absent or invalid.

### `require_role` — function · line 116

```
def require_role(required_role: str)
```

This dependency factory returns a checker that allows users with the requested role or the `admin` role and otherwise raises HTTP 403.

### `signup` — API endpoint · line 139

```
def signup(request: SignupRequest, db: Session=Depends(get_db)) -> AuthResponse
```

This `POST /auth/signup` endpoint registers a user from a `SignupRequest`, creates access and refresh tokens, updates activity, and returns an `AuthResponse`.

### `login` — API endpoint · line 192

```
def login(request: LoginRequest, response: Response, db: Session=Depends(get_db)) -> AuthResponse
```

This `POST /auth/login` endpoint verifies submitted credentials, creates an authenticated session, and returns an `AuthResponse` while configuring the response for refresh-token handling.

### `refresh` — API endpoint · line 257

```
def refresh(response: Response, db: Session=Depends(get_db)) -> AuthResponse
```

This `POST /auth/refresh` endpoint uses the refresh-token cookie to rotate the refresh token and return a new access-token response.

### `logout` — API endpoint · line 285

```
def logout(request: Request, response: Response, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> MessageResponse
```

This `POST /auth/logout` endpoint revokes the user's refresh-token session and clears its refresh-token cookie.

### `request_password_reset` — API endpoint · line 319

```
def request_password_reset(request: PasswordResetRequest, db: Session=Depends(get_db)) -> PasswordResetResponse
```

This password-reset endpoint accepts an email request and returns a response for the password-reset flow without exposing account credentials.

### `confirm_password_reset` — API endpoint · line 356

```
def confirm_password_reset(request: PasswordResetConfirmRequest, db: Session=Depends(get_db)) -> MessageResponse
```

This password-reset endpoint accepts a reset token and new password, consumes the token, and returns a confirmation response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/schemas/auth.py](/files/backend/app/schemas/auth.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)

Libraries: `datetime`, `typing`, `fastapi`, `fastapi.security`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
