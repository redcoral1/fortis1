---
type: Source File
title: frontend/src/pages/SearchPage.jsx
description: Renders a catalog search screen for care services and health content, including preferred-unit settings and result-click tracking.
resource: frontend/src/pages/SearchPage.jsx
tags:
- javascript
- page-screen
role: Page (screen)
language: javascript
lines: 218
symbols: 4
source_sha256: e4958e6c3c673647be2d0f5e10d43afc5e4ea6cbb3f7646651828c127d42eaf9
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Renders a catalog search screen for care services and health content, including preferred-unit settings and result-click tracking.

# Functions and classes

### `SearchPage` — React component · line 11

```
export default function SearchPage()
```

SearchPage loads the saved preferred unit and renders search controls, catalog results, and status messages for searches and result clicks.

### `handleChange` — function · line 44

```
const handleChange = (e) =>
```

handleChange(event) updates the form field named by the event target and clears the search validation error.

### `handleSubmit` — function · line 53

```
const handleSubmit = async (e) =>
```

handleSubmit(event) validates the query and preferred unit ID, calls the catalog search API with the content option, and stores the results or an error.

### `handleResultClick` — function · line 88

```
const handleResultClick = async (item, category) =>
```

handleResultClick(item, category) records the selected result's entity type and ID against the current search ID and updates click status messages.

# Dependencies

Project files this file uses:

- [frontend/src/services/api.js](/files/frontend/src/services/api.js.md)
- [frontend/src/components/SearchResults.jsx](/files/frontend/src/components/SearchResults.jsx.md)

Libraries: `react`

# Related

- [Architecture overview](/architecture.md)
