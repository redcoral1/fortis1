---
type: Source File
title: frontend/src/pages/ConsentPage.jsx
description: Renders a screen for viewing and saving account consent and search preferences.
resource: frontend/src/pages/ConsentPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 179
symbols: 4
source_sha256: f6480663e9de6678d5c4bb828f76b7f98a5cd97d68dded9ea3f1a92572602451
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Renders a screen for viewing and saving account consent and search preferences.

# Functions and classes

### `ConsentPage` — React component · line 11

```
export default function ConsentPage()
```

ConsentPage loads the account's consent and preferences, then renders controls for personalization, notification targeting, preferred unit, and online consultation preference.

### `loadSettings` — function · line 18

```
const loadSettings = async () =>
```

loadSettings takes no arguments, fetches consent and preferences, updates the form fields, and records loading or error state.

### `handleChange` — function · line 40

```
const handleChange = (e) =>
```

handleChange(event) updates the form field named by the event target and clears the success message.

### `handleSubmit` — function · line 49

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the preferred unit ID, saves consent and preferences through the API, and sets success or error state.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
