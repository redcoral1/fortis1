---
type: Source File
title: frontend/src/auth/AuthContext.jsx
description: Provides React authentication state and actions to components throughout the application.
resource: frontend/src/auth/AuthContext.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 78
symbols: 2
source_sha256: 8e41a92bf61a631fb2e1fc374dcb6609f1db7947359142d1f561c3fb5ba2db35
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Provides React authentication state and actions to components throughout the application.

# Functions and classes

### `AuthProvider` — React component · line 6

```
export function AuthProvider({ children })
```

Provides its children with the current user, authentication status, loading state, and authentication actions while checking for a session with the refresh endpoint on mount.

### `useAuth` — React hook · line 71

```
export function useAuth()
```

Returns the authentication context value and throws an error if called outside an AuthProvider.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
