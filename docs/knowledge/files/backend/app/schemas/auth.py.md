---
type: Source File
title: backend/app/schemas/auth.py
description: Defines Pydantic request and response schemas for signup, login, password reset, authentication, and validation errors.
resource: backend/app/schemas/auth.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 156
symbols: 16
source_sha256: 4475106a2521900f067ee0a937a43e6ce946ec67b8ef24edc195b25d64402955
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for signup, login, password reset, authentication, and validation errors.

# Functions and classes

### `_agentic_lenient_value` — function · line 12

```
def _agentic_lenient_value(cls, name, value)
```

Takes a model class, field name, and value, and converts certain database values to the declared field type, including numbers or dates to strings, numeric values to integers, datetimes to dates, and JSON strings to lists or dictionaries; otherwise it returns the value unchanged.

### `SignupRequest` — class · line 59

```
class SignupRequest(BaseModel)
```

Validates signup input with an email address of at most 320 characters and a password between 12 and 128 characters.

### `LoginRequest` — class · line 66

```
class LoginRequest(BaseModel)
```

Validates login input with an email address of at most 320 characters and a password between 1 and 128 characters.

### `UserSummary` — class · line 73

```
class UserSummary(BaseModel)
```

Defines the user details returned in authentication responses: optional ID, email, `user` or `admin` role, and sample-data flag.

#### `UserSummary._agentic_lenient` — method · line 84

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `UserSummary` field.

### `AuthResponse` — class · line 88

```
class AuthResponse(BaseModel)
```

Defines a successful authentication response with optional access token, bearer token type, expiration time in seconds, and user summary.

#### `AuthResponse._agentic_lenient` — method · line 98

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `AuthResponse` field.

### `PasswordResetRequest` — class · line 102

```
class PasswordResetRequest(BaseModel)
```

Validates a password-reset request containing an email address of at most 320 characters.

### `PasswordResetResponse` — class · line 108

```
class PasswordResetResponse(BaseModel)
```

Defines a password-reset response with an optional message and delivery-availability flag.

#### `PasswordResetResponse._agentic_lenient` — method · line 116

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `PasswordResetResponse` field.

### `PasswordResetConfirmRequest` — class · line 120

```
class PasswordResetConfirmRequest(BaseModel)
```

Validates password-reset confirmation input with a token between 32 and 512 characters and a new password between 12 and 128 characters.

### `MessageResponse` — class · line 127

```
class MessageResponse(BaseModel)
```

Defines a generic response containing an optional message string.

#### `MessageResponse._agentic_lenient` — method · line 134

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `MessageResponse` field.

### `ErrorResponse` — class · line 138

```
class ErrorResponse(BaseModel)
```

Defines an error response containing a required error string.

### `ValidationErrorDetail` — class · line 144

```
class ValidationErrorDetail(BaseModel)
```

Defines one validation-error detail with a required field name and message.

### `ValidationError` — class · line 151

```
class ValidationError(BaseModel)
```

Defines a validation-error response with a required error string and a list of field-level details.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`

# Related

- [Architecture overview](/architecture.md)
