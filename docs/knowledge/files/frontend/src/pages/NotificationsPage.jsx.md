---
type: Source File
title: frontend/src/pages/NotificationsPage.jsx
description: Renders notification history from the notifications API, including loading, error, empty, and populated states.
resource: frontend/src/pages/NotificationsPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 101
symbols: 2
source_sha256: 6cd27d300738602e0b503556ab2947314a431ef48b193e71f02331553f169361
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Renders notification history from the notifications API, including loading, error, empty, and populated states.

# Functions and classes

### `formatDate` — function · line 5

```
function formatDate(value)
```

formatDate(value) returns a localized medium-date and short-time string for a valid date value, or “Date unavailable” if the value is missing or invalid.

### `NotificationsPage` — React component · line 15

```
export default function NotificationsPage()
```

NotificationsPage() fetches up to 20 notifications and renders their category, status, message, creation date, sample-data label, and total history count, with loading, retry, and empty states.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/SampleDataLabel.jsx](/files/frontend/src/components/SampleDataLabel.jsx.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
