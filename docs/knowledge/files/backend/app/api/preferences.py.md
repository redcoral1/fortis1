---
type: Source File
title: backend/app/api/preferences.py
description: This file provides authenticated API routes for reading and updating a user's preferred unit and online-consultation setting.
resource: backend/app/api/preferences.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 98
symbols: 2
source_sha256: 562373599d8a568ac354da1883b2aab5e17ef7b13ecbc01c08e533e02672097d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

This file provides authenticated API routes for reading and updating a user's preferred unit and online-consultation setting.

# Functions and classes

### `get_preferences` — API endpoint · line 30

```
def get_preferences(current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> PreferencesResponse
```

This `GET /api/preferences` endpoint returns the authenticated user's preferred unit and online-consultation preference, defaulting to no unit and false when no record exists.

### `update_preferences` — API endpoint · line 58

```
def update_preferences(request: PreferencesRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> PreferencesResponse
```

This `PUT /api/preferences` endpoint creates or updates the authenticated user's preferred unit and online-consultation preference and returns the saved values.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/schemas/personalization.py](/files/backend/app/schemas/personalization.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/services/personalization.py](/files/backend/app/services/personalization.py.md)

Libraries: `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
