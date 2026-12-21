---
type: Source File
title: frontend/src/components/SearchResults.jsx
description: Renders grouped search results for doctors, specialties, services, packages, articles, and videos.
resource: frontend/src/components/SearchResults.jsx
tags:
- javascript
- ui-component
role: UI component
language: javascript
lines: 104
symbols: 1
source_sha256: f31644f27140fa2a41284fb3e0f85fe39c10125bf1e2adf6787061bdf113ac29
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Renders grouped search results for doctors, specialties, services, packages, articles, and videos.

# Functions and classes

### `SearchResults` — React component · line 12

```
export default function SearchResults({ groups, searchId, sampleData = false, onResultClick = ()
```

Accepts result groups, a search ID, sample-data status, and click handling state, then renders populated result groups with result details and View buttons or an empty-results message.

# Dependencies

Project files this file uses:

- [frontend/src/components/SampleDataLabel.jsx](/files/frontend/src/components/SampleDataLabel.jsx.md)

# Related

- [Architecture overview](/architecture.md)
