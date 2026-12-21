---
type: Source File
title: frontend/src/pages/LoginPage.jsx
description: Renders the login screen and authenticates users with their email address and password.
resource: frontend/src/pages/LoginPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 113
symbols: 3
source_sha256: 2a002fbfc595a2e7143a1e6a5b66500c7416edf0d978892947b819b00f8c545f
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Renders the login screen and authenticates users with their email address and password.

# Functions and classes

### `LoginPage` — React component · line 10

```
export default function LoginPage({ onAuthenticated })
```

LoginPage renders the login form and, after successful authentication, stores the access token, calls the optional authentication callback, and navigates to the home route.

### `handleChange` — function · line 16

```
const handleChange = (e) =>
```

handleChange(event) updates the form field named by the event target and clears the login error.

### `handleSubmit` — function · line 25

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the email and password, calls the login API, stores a returned access token, invokes the optional authentication callback, and navigates home or displays an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
