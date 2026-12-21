---
type: Source File
title: frontend/src/App.jsx
description: Sets up Fortis1 authentication context, shared page shells, and browser routes for public and signed-in screens.
resource: frontend/src/App.jsx
tags:
- javascript
- app-shell-and-routing
role: App shell and routing
language: javascript
lines: 120
symbols: 8
source_sha256: acca5d96a2315439c12b8c7e83676c2f7d4643394a30609357ccb7fb9ba8cc06
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Sets up Fortis1 authentication context, shared page shells, and browser routes for public and signed-in screens.

- Screens (routes): `/login`, `/signup`, `/password-reset`, `search`, `consent`, `notifications`, `*`

# Functions and classes

### `Brand` — React component · line 12

```
function Brand()
```

Renders the Fortis1 name and SVG brand mark.

### `AppShell` — React component · line 24

```
function AppShell()
```

Renders the signed-in header with Home, Find care, Notifications, and Consent navigation, the user email, a sign-out button, and the current route’s outlet.

### `handleSignOut` — function · line 28

```
const handleSignOut = async () =>
```

Asynchronously calls the authentication context’s sign-out function and navigates to /login even if sign-out fails.

### `PublicShell` — React component · line 60

```
function PublicShell()
```

Renders the public account header and outlet, or redirects an already signed-in user to /; it passes the authentication acceptance callback to the outlet.

### `LoginRoute` — React component · line 80

```
function LoginRoute()
```

Renders LoginPage and supplies the authentication context’s acceptAuthentication callback as its onAuthenticated prop.

### `SignupRoute` — React component · line 85

```
function SignupRoute()
```

Renders SignupPage and supplies the authentication context’s acceptAuthentication callback as its onAuthenticated prop.

### `AppRoutes` — React component · line 90

```
function AppRoutes()
```

Renders routes for login, signup, password reset, and protected home, search, consent, and notifications screens, redirecting unmatched paths to /.

### `App` — React component · line 111

```
export default function App()
```

Renders the application inside BrowserRouter and AuthProvider, with AppRoutes as its routed content.

# Dependencies

Project files this file uses:

- [frontend/src/auth/AuthContext.jsx](/files/frontend/src/auth/AuthContext.jsx.md)
- [frontend/src/auth/ProtectedRoute.jsx](/files/frontend/src/auth/ProtectedRoute.jsx.md)
- [frontend/src/pages/ConsentPage.jsx](/files/frontend/src/pages/ConsentPage.jsx.md)
- [frontend/src/pages/HomePage.jsx](/files/frontend/src/pages/HomePage.jsx.md)
- [frontend/src/pages/LoginPage.jsx](/files/frontend/src/pages/LoginPage.jsx.md)
- [frontend/src/pages/NotificationsPage.jsx](/files/frontend/src/pages/NotificationsPage.jsx.md)
- [frontend/src/pages/PasswordResetPage.jsx](/files/frontend/src/pages/PasswordResetPage.jsx.md)
- [frontend/src/pages/SearchPage.jsx](/files/frontend/src/pages/SearchPage.jsx.md)
- [frontend/src/pages/SignupPage.jsx](/files/frontend/src/pages/SignupPage.jsx.md)

Libraries: `react-router-dom`

# Related

- [Architecture overview](/architecture.md)
