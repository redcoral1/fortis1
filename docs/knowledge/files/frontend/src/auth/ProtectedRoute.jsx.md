---
type: Source File
title: frontend/src/auth/ProtectedRoute.jsx
description: Restricts a route to authenticated users, showing a session-checking state while authentication is loading.
resource: frontend/src/auth/ProtectedRoute.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 17
symbols: 1
source_sha256: b59817b66b7be58237565670b294ab62bd17f35f78905eb8dd31e465c9a2166a
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Restricts a route to authenticated users, showing a session-checking state while authentication is loading.

# Functions and classes

### `ProtectedRoute` — React component · line 4

```
export default function ProtectedRoute({ children })
```

Reads authentication state from useAuth, renders a loading status while the session is checked, redirects unauthenticated users to /login, and otherwise renders its children or the nested Outlet.

# Dependencies

Project files this file uses:

- [frontend/src/auth/AuthContext.jsx](/files/frontend/src/auth/AuthContext.jsx.md)

Libraries: `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
