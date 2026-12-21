---
type: Source File
title: frontend/src/services/api.js
description: Provides API endpoint functions and shared authentication-aware fetch handling for the frontend.
resource: frontend/src/services/api.js
tags:
- javascript
- api-client
role: API client
language: javascript
lines: 202
symbols: 25
source_sha256: e0415625146639c8b77359042c249ed9b7d9ca647f7998b0097df46f8a57a4b5
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Provides API endpoint functions and shared authentication-aware fetch handling for the frontend.

# Functions and classes

### `setAccessToken` — function · line 7

```
export function setAccessToken(token)
```

Stores the supplied access token in module state, converting a falsy value to null.

### `getAccessToken` — function · line 11

```
export function getAccessToken()
```

Returns the access token currently stored in module state.

### `setUnauthorizedHandler` — function · line 15

```
export function setUnauthorizedHandler(handler)
```

Stores the supplied function as the unauthorized callback, or clears it if the argument is not a function.

### `ApiError` — class · line 19

```
class ApiError extends Error
```

Defines an Error subclass for API failures, carrying an HTTP status and response body.

#### `ApiError.constructor` — method · line 20

```
constructor(message, status, body)
```

Accepts a message, status, and body, and initializes an ApiError with those values.

### `readResponse` — function · line 28

```
async function readResponse(response)
```

Reads a fetch response and returns null for an empty or 204 response, parsed JSON when possible, or response text otherwise.

### `errorMessage` — function · line 39

```
function errorMessage(body, fallback)
```

Selects an error string from a response body’s error, detail, or message field, falling back to the supplied message.

### `refreshAccessToken` — function · line 48

```
async function refreshAccessToken()
```

Posts to /auth/refresh using the cookie credentials, stores a returned access token, and resolves to whether refresh succeeded.

### `request` — function · line 75

```
async function request(path, options = {})
```

Fetches an API path with optional authentication and request options, retries an authenticated 401 once after token refresh, and returns the parsed body or throws ApiError.

### `jsonBody` — function · line 109

```
function jsonBody(value)
```

Serializes a value to a JSON string for use as a request body.

### `signup` — function · line 113

```
export const signup = (payload) =>
```

Posts the supplied payload to /auth/signup and returns the parsed response.

### `login` — function · line 118

```
export const login = (payload) =>
```

Posts the supplied payload to /auth/login and returns the parsed response.

### `refresh` — function · line 123

```
export const refresh = () =>
```

Runs the access-token refresh process and resolves to its success boolean.

### `logout` — function · line 125

```
export const logout = () =>
```

Posts to /auth/logout with authentication and returns the parsed response.

### `requestPasswordReset` — function · line 130

```
export const requestPasswordReset = (payload) =>
```

Posts the supplied payload to /auth/password-reset/request and returns the parsed response.

### `confirmPasswordReset` — function · line 135

```
export const confirmPasswordReset = (payload) =>
```

Posts the supplied payload to /auth/password-reset/confirm and returns the parsed response.

### `searchCatalog` — function · line 140

```
export function searchCatalog({ q, preferred_unit_id, include_content = true })
```

Gets /api/search with q, optional preferred_unit_id, and include_content query parameters using authentication.

### `recordSearchClick` — function · line 150

```
export const recordSearchClick = (searchId, payload) =>
```

Posts the supplied payload to /api/search/{searchId}/clicks using authentication.

### `getConsent` — function · line 156

```
export const getConsent = () =>
```

Gets /api/consent using authentication.

### `updateConsent` — function · line 158

```
export const updateConsent = (payload) =>
```

Puts the supplied payload to /api/consent using authentication.

### `getPreferences` — function · line 164

```
export const getPreferences = () =>
```

Gets /api/preferences using authentication.

### `updatePreferences` — function · line 166

```
export const updatePreferences = (payload) =>
```

Puts the supplied payload to /api/preferences using authentication.

### `getHome` — function · line 172

```
export const getHome = () =>
```

Gets /api/home using authentication.

### `recordPersonalizationEvent` — function · line 174

```
export const recordPersonalizationEvent = (payload) =>
```

Posts the supplied payload to /api/personalization/events using authentication.

### `getNotifications` — function · line 180

```
export function getNotifications(limit = 20)
```

Gets /api/notifications with the requested limit, defaulting to 20, using authentication.

# Related

- [Architecture overview](/architecture.md)
