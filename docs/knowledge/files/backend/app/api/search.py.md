---
type: Source File
title: backend/app/api/search.py
description: This file defines API routes for searching catalog and sample content and recording authenticated users' result clicks.
resource: backend/app/api/search.py
tags:
- python
- api-routes
role: API routes
language: python
lines: 211
symbols: 2
source_sha256: 841168f7c40c5ddc74f6d7d6dca4f5b920d34f3def9638df8137adf6e5d56fce
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

This file defines API routes for searching catalog and sample content and recording authenticated users' result clicks.

# Functions and classes

### `search` — API endpoint · line 38

```
def search(q: str=Query(..., min_length=1, max_length=500), preferred_unit_id: Optional[int]=Query(default=None), include_content: bool=Query(default=True), current_user: Optional[User]=Depends(get_current_user_optional), db: Session=Depends(get_db)) -> SearchResponse
```

This `GET /api/search` endpoint passes the query, optional preferred unit, content flag, and optional user to the search service, then returns grouped doctor, specialty, service, package, blog, and video results.

### `record_search_click` — API endpoint · line 170

```
def record_search_click(search_id: int, request: ClickRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db)) -> ClickResponse
```

This `POST /api/search/{search_id}/clicks` endpoint records a click on a search result for the authenticated user and returns the click event.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/schemas/search.py](/files/backend/app/schemas/search.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/services/search.py](/files/backend/app/services/search.py.md)

Libraries: `typing`, `fastapi`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
