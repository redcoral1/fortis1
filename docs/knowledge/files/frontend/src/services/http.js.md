---
type: Source File
title: frontend/src/services/http.js
description: Provides a shared JSON-oriented fetch helper that builds API URLs and reports readable request errors.
resource: frontend/src/services/http.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 101
symbols: 5
source_sha256: e2375ca5cd03edbeabc9b26e35687495370858f2c3e96af2c6b500c60865c160
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Provides a shared JSON-oriented fetch helper that builds API URLs and reports readable request errors.

# Functions and classes

### `toQuery` — function · line 9

```
function toQuery(params)
```

Converts a parameter object into a URL query string, omitting empty values and adding each array item as a repeated parameter.

### `withBase` — function · line 21

```
function withBase(path)
```

Adds the /api base to a relative path unless it is already based there or is an absolute HTTP(S) URL.

### `messageFrom` — function · line 29

```
function messageFrom(data, status)
```

Builds a readable error message from response detail, message, or error data, including formatted validation locations, with an HTTP-status fallback.

### `readBody` — function · line 46

```
async function readBody(response)
```

Reads a response as null for 204 or empty bodies, parsed JSON when possible, and text when JSON parsing fails.

### `request` — function · line 67

```
export async function request(path, options = {})
```

Fetches a path with the /api base, optional query parameters and request body, then returns parsed response data or throws an Error containing the status and response data.

# Related

- [Architecture overview](/architecture.md)
