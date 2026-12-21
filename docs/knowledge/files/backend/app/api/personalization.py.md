---
type: Source File
title: backend/app/api/personalization.py
description: This file defines authenticated API routes for consent, user preferences, personalized home content, and personalization events.
resource: backend/app/api/personalization.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 414
symbols: 7
source_sha256: 3677f88fd56252ff3081fc13e7294cdcbe3de4a8c65cc42bfb70822c94503a76
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

This file defines authenticated API routes for consent, user preferences, personalized home content, and personalization events.

# Functions and classes

### `get_consent` — API endpoint · line 53

```
def get_consent(current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> ConsentResponse
```

This `GET /api/consent` endpoint returns the authenticated user's consent flags, using false defaults and the account creation time when no consent record exists.

### `update_consent` — API endpoint · line 84

```
def update_consent(request: ConsentRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> ConsentResponse
```

This `PUT /api/consent` endpoint creates or updates the authenticated user's personalization and notification-targeting consent flags and returns them.

### `get_preferences` — API endpoint · line 127

```
def get_preferences(current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> PreferencesResponse
```

This `GET /api/preferences` endpoint returns the authenticated user's preferred unit and online-consultation preference, with defaults when no preference exists.

### `update_preferences` — API endpoint · line 155

```
def update_preferences(request: PreferencesRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> PreferencesResponse
```

This `PUT /api/preferences` endpoint creates or updates the authenticated user's preferred unit and online-consultation preference and returns the saved values.

### `get_home` — API endpoint · line 197

```
def get_home(current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> HomeResponse
```

This `GET /api/home` endpoint returns personalized home content for the authenticated user using the database session.

### `_get_entity_title` — function · line 280

```
def _get_entity_title(db: Session, entity_type: str, entity_id: int) -> str
```

This helper resolves a title for an entity identified by its type and identifier using the database session.

### `record_personalization_event` — API endpoint · line 316

```
def record_personalization_event(request: PersonalizationEventRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> PersonalizationEventResponse
```

This endpoint records a personalization event for the authenticated user and invokes the corresponding event-processing logic.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/schemas/personalization.py](/files/backend/app/schemas/personalization.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/services/personalization.py](/files/backend/app/services/personalization.py.md)

Libraries: `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
