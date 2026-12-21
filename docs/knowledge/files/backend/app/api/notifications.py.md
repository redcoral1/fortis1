---
type: Source File
title: backend/app/api/notifications.py
description: This file provides an authenticated API route for listing a user's notification history and candidates.
resource: backend/app/api/notifications.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 66
symbols: 1
source_sha256: c08fdfc8f967e5f195d51bf1324c6328748db2cdda6a37bc00d194eb48bc2ae4
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

This file provides an authenticated API route for listing a user's notification history and candidates.

# Functions and classes

### `get_notifications` — API endpoint · line 34

```
def get_notifications(limit: int=Query(default=20, ge=1, le=100), current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> NotificationsResponse
```

This `GET /api/notifications` endpoint retrieves up to the requested number of the authenticated user's notifications and returns their items and total count.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/schemas/personalization.py](/files/backend/app/schemas/personalization.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)

Libraries: `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
