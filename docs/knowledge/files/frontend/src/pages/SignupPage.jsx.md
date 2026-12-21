---
type: Source File
title: frontend/src/pages/SignupPage.jsx
description: Renders the account-creation screen and signs users up with an email address and password.
resource: frontend/src/pages/SignupPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 115
symbols: 3
source_sha256: 7a61af1f8f2bb9b209c16e30bff341560b4720655b74b5b79d8c422e82495ca9
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Renders the account-creation screen and signs users up with an email address and password.

# Functions and classes

### `SignupPage` — React component · line 10

```
export default function SignupPage({ onAuthenticated })
```

SignupPage renders the signup form and, after successful account creation, stores the access token, calls the optional authentication callback, and navigates to the home route.

### `handleChange` — function · line 16

```
const handleChange = (e) =>
```

handleChange(event) updates the form field named by the event target and clears the signup error.

### `handleSubmit` — function · line 25

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the email and password, calls the signup API, stores a returned access token, invokes the optional authentication callback, and navigates home or displays an error.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
