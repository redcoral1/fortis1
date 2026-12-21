---
type: Source File
title: frontend/src/services/api.contract.test.jsx
description: Tests that the authentication API client sends signup, login, refresh, and password-reset requests to their contracted routes.
resource: frontend/src/services/api.contract.test.jsx
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 50
symbols: 1
source_sha256: 8b0e6cb630df376037562beb373555b53927e709d6e6813f3b2202946127d13e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Tests that the authentication API client sends signup, login, refresh, and password-reset requests to their contracted routes.

# Functions and classes

### `jsonResponse` — function · line 4

```
function jsonResponse(body, status = 200)
```

jsonResponse(body, status) returns a mock fetch response with an HTTP success flag, status code, and JSON-encoded body.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `vitest`

# Related

- [Architecture overview](/architecture.md)
