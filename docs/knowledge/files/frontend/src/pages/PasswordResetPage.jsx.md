---
type: Source File
title: frontend/src/pages/PasswordResetPage.jsx
description: Renders a screen for requesting password-reset instructions or setting a new password with a reset token.
resource: frontend/src/pages/PasswordResetPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 190
symbols: 4
source_sha256: 09b9d80051cb2358f5a97727642990fd1b3d2e0b412191ef1ae6cdf27f248611
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Renders a screen for requesting password-reset instructions or setting a new password with a reset token.

# Functions and classes

### `PasswordResetPage` — React component · line 11

```
export default function PasswordResetPage()
```

PasswordResetPage renders request and confirmation modes with their respective email or token and new-password forms.

### `handleChange` — function · line 19

```
const handleChange = (e) =>
```

handleChange(event) updates the form field named by the event target and clears the current error and success messages.

### `handleModeChange` — function · line 29

```
const handleModeChange = (nextMode) =>
```

handleModeChange(nextMode) switches between reset-request and password-confirmation modes and clears messages and delivery status.

### `handleSubmit` — function · line 36

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the active mode's inputs, calls the corresponding password-reset API, and updates submission, error, and success state.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`, `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
