---
type: Source File
title: backend/app/services/auth.py
description: Provides password hashing, access and refresh token management, user lookup and creation, password-reset token handling, and user activity updates.
resource: backend/app/services/auth.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 302
symbols: 18
source_sha256: ec48b5b545dcc223035a88620622cf208be58a4937062a6ee3e0120cb774ff4e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Provides password hashing, access and refresh token management, user lookup and creation, password-reset token handling, and user activity updates.

# Functions and classes

### `hash_password` — function · line 38

```
def hash_password(password: str) -> str
```

hash_password(password) returns a bcrypt hash of the supplied password.

### `verify_password` — function · line 43

```
def verify_password(plain_password: str, hashed_password: str) -> bool
```

verify_password(plain_password, hashed_password) returns whether the supplied password matches the stored hash.

### `create_access_token` — function · line 48

```
def create_access_token(user_id: int, role: str, expires_delta: Optional[timedelta]=None) -> Tuple[str, int]
```

create_access_token(user_id, role, expires_delta) returns an HS256 access JWT and its lifetime in seconds, using the default 15-minute lifetime when no duration is supplied.

### `create_refresh_token` — function · line 72

```
def create_refresh_token() -> str
```

create_refresh_token() returns a cryptographically random URL-safe refresh token.

### `hash_token` — function · line 77

```
def hash_token(token: str) -> str
```

hash_token(token) returns the SHA-256 hex digest of the supplied token.

### `create_refresh_token_record` — function · line 82

```
def create_refresh_token_record(db: Session, user_id: int) -> Tuple[str, datetime]
```

create_refresh_token_record(db, user_id) creates and persists a refresh-token record and returns its raw token and expiry time.

### `verify_refresh_token` — function · line 104

```
def verify_refresh_token(db: Session, raw_token: str) -> Optional[User]
```

verify_refresh_token(db, raw_token) returns the associated user for an unrevoked, unexpired refresh token, or None if the token is invalid.

### `rotate_refresh_token` — function · line 124

```
def rotate_refresh_token(db: Session, old_raw_token: str) -> Optional[Tuple[str, datetime, int]]
```

rotate_refresh_token(db, old_raw_token) revokes a valid refresh token, creates a replacement, and returns the new token, its expiry, and the user ID, or None if the old token is invalid.

### `revoke_refresh_token` — function · line 150

```
def revoke_refresh_token(db: Session, raw_token: str) -> bool
```

revoke_refresh_token(db, raw_token) marks a matching unrevoked refresh token as revoked and returns whether a record was found.

### `revoke_all_user_refresh_tokens` — function · line 171

```
def revoke_all_user_refresh_tokens(db: Session, user_id: int) -> None
```

revoke_all_user_refresh_tokens(db, user_id) revokes all unrevoked refresh-token records for the specified user.

### `decode_access_token` — function · line 180

```
def decode_access_token(token: str) -> Optional[dict]
```

decode_access_token(token) validates and decodes an HS256 JWT access token, returning its payload or None if it is invalid or not an access token.

### `get_user_by_id` — function · line 196

```
def get_user_by_id(db: Session, user_id: int) -> Optional[User]
```

get_user_by_id(db, user_id) looks up and returns the user with the specified database ID.

### `get_user_by_email` — function · line 201

```
def get_user_by_email(db: Session, email: str) -> Optional[User]
```

get_user_by_email(db, email) looks up and returns the user associated with the supplied email address.

### `create_user` — function · line 206

```
def create_user(db: Session, email: str, password: str, role: str='user') -> User
```

create_user(db, ...) creates and persists a user from the supplied registration data and returns the created user.

### `create_password_reset_token` — function · line 224

```
def create_password_reset_token(db: Session, user_id: int) -> str
```

create_password_reset_token(db, ...) creates a password-reset token record with the configured one-hour expiry.

### `verify_password_reset_token` — function · line 245

```
def verify_password_reset_token(db: Session, raw_token: str) -> Optional[User]
```

verify_password_reset_token(db, ...) checks a password-reset token and returns the associated valid reset-token record or None.

### `use_password_reset_token` — function · line 265

```
def use_password_reset_token(db: Session, raw_token: str, new_password: str) -> bool
```

use_password_reset_token(db, ...) marks a password-reset token as used so it cannot be used again.

### `update_last_active` — function · line 296

```
def update_last_active(db: Session, user_id: int) -> None
```

update_last_active(db, user_id) updates the specified user's last-active timestamp.

# Dependencies

Project files this file uses:

- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `hashlib`, `secrets`, `datetime`, `typing`, `jose`, `passlib.context`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
