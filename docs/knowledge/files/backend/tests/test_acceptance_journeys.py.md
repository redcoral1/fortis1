---
type: Source File
title: backend/tests/test_acceptance_journeys.py
description: Exercises end-to-end API journeys for authentication, search, consent and personalization, protected routes, and health checks.
resource: backend/tests/test_acceptance_journeys.py
tags:
- python
- tests
role: Tests
language: python
lines: 432
symbols: 33
source_sha256: e17f716e1fa9bb472a98533187a8b44411aa00bed5cc6577b0f0e197eadd37b0
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Exercises end-to-end API journeys for authentication, search, consent and personalization, protected routes, and health checks.

# Functions and classes

### `test_client` — function · line 53

```
def test_client()
```

Creates tables, attempts to seed mock data, and yields a TestClient for the application.

### `db_session` — function · line 73

```
def db_session()
```

Provides a SessionLocal database session to a test and closes it afterward.

### `sample_user` — function · line 83

```
def sample_user(db_session: Session)
```

Creates and returns a committed regular test user with a hashed password and a unique customer ID.

### `auth_headers` — function · line 99

```
def auth_headers(sample_user: User)
```

Creates and returns a Bearer access-token header for the sample user.

### `admin_user` — function · line 106

```
def admin_user(db_session: Session)
```

Creates and returns a committed admin test user with a hashed password and a unique customer ID.

### `TestAuthenticationJourneys` — class · line 121

```
class TestAuthenticationJourneys
```

Groups acceptance tests for account signup, login, and password-reset requests.

#### `TestAuthenticationJourneys.test_signup_creates_account` — method · line 124

```
def test_signup_creates_account(self, test_client: TestClient, db_session: Session)
```

Posts valid signup data to /api/auth/signup and checks for a created account response with a bearer token and regular-user details.

#### `TestAuthenticationJourneys.test_signup_rejects_duplicate_email` — method · line 140

```
def test_signup_rejects_duplicate_email(self, test_client: TestClient, sample_user: User)
```

Posts signup data using an existing user's email and asserts the endpoint returns HTTP 409.

#### `TestAuthenticationJourneys.test_login_success` — method · line 151

```
def test_login_success(self, test_client: TestClient, sample_user: User)
```

Posts valid credentials to /api/auth/login and checks for a successful response containing an access token and the user's email.

#### `TestAuthenticationJourneys.test_login_rejects_invalid_credentials` — method · line 165

```
def test_login_rejects_invalid_credentials(self, test_client: TestClient)
```

Posts credentials for a nonexistent account to /api/auth/login and asserts HTTP 401 with a generic invalid-credentials detail.

#### `TestAuthenticationJourneys.test_password_reset_request_returns_same_response` — method · line 177

```
def test_password_reset_request_returns_same_response(self, test_client: TestClient)
```

Requests password resets for existing and nonexistent email addresses and asserts both receive HTTP 202 with the same message.

### `TestSearchJourneys` — class · line 193

```
class TestSearchJourneys
```

Groups acceptance tests for search results, matching, ordering, history, and click recording.

#### `TestSearchJourneys.test_search_returns_grouped_results` — method · line 196

```
def test_search_returns_grouped_results(self, test_client: TestClient, auth_headers: dict)
```

Sends a search request and checks that results are returned in groups.

#### `TestSearchJourneys.test_search_tolerates_typos` — method · line 211

```
def test_search_tolerates_typos(self, test_client: TestClient, auth_headers: dict)
```

Sends a misspelled search query and checks that the search response tolerates the typo.

#### `TestSearchJourneys.test_semantic_search_heart_pain` — method · line 223

```
def test_semantic_search_heart_pain(self, test_client: TestClient, auth_headers: dict, db_session: Session)
```

Searches for heart-pain wording and checks the semantic-search response.

#### `TestSearchJourneys.test_location_aware_search` — method · line 244

```
def test_location_aware_search(self, test_client: TestClient, auth_headers: dict, db_session: Session)
```

Sends a search with location context and checks the location-aware results.

#### `TestSearchJourneys.test_doctor_ordering` — method · line 259

```
def test_doctor_ordering(self, test_client: TestClient, auth_headers: dict)
```

Sends a doctor search and checks the order of the returned doctors.

#### `TestSearchJourneys.test_content_search_returns_blogs_and_videos` — method · line 275

```
def test_content_search_returns_blogs_and_videos(self, test_client: TestClient, auth_headers: dict)
```

Searches content and checks that the response includes blogs and videos.

#### `TestSearchJourneys.test_search_creates_history_record` — method · line 287

```
def test_search_creates_history_record(self, test_client: TestClient, auth_headers: dict, sample_user: User, db_session: Session)
```

Performs a search and checks that a SearchHistory record is created.

#### `TestSearchJourneys.test_click_recording` — method · line 305

```
def test_click_recording(self, test_client: TestClient, auth_headers: dict, sample_user: User, db_session: Session)
```

Records a click through the API and checks the click-recording behavior.

### `TestConsentAndPersonalization` — class · line 332

```
class TestConsentAndPersonalization
```

Groups acceptance tests for consent, preferences, home content, and notifications.

#### `TestConsentAndPersonalization.test_consent_read` — method · line 335

```
def test_consent_read(self, test_client: TestClient, auth_headers: dict)
```

Requests consent data and checks the returned consent response.

#### `TestConsentAndPersonalization.test_consent_update` — method · line 343

```
def test_consent_update(self, test_client: TestClient, auth_headers: dict)
```

Submits a consent update and checks the returned update response.

#### `TestConsentAndPersonalization.test_preferences_read` — method · line 358

```
def test_preferences_read(self, test_client: TestClient, auth_headers: dict)
```

Requests user preferences and checks the returned preferences.

#### `TestConsentAndPersonalization.test_preferences_update` — method · line 366

```
def test_preferences_update(self, test_client: TestClient, auth_headers: dict)
```

Submits a preferences update and checks the returned update response.

#### `TestConsentAndPersonalization.test_home_content` — method · line 380

```
def test_home_content(self, test_client: TestClient, auth_headers: dict)
```

Requests personalized home content and checks the response.

#### `TestConsentAndPersonalization.test_notifications_list` — method · line 392

```
def test_notifications_list(self, test_client: TestClient, auth_headers: dict)
```

Requests the notifications list and checks the response.

### `TestProtectedRoutes` — class · line 402

```
class TestProtectedRoutes
```

Groups tests of access control for protected API routes.

#### `TestProtectedRoutes.test_unauthenticated_access_rejected` — method · line 405

```
def test_unauthenticated_access_rejected(self, test_client: TestClient)
```

Requests a protected route without authentication and asserts the request is rejected.

#### `TestProtectedRoutes.test_authenticated_access_allowed` — method · line 410

```
def test_authenticated_access_allowed(self, test_client: TestClient, auth_headers: dict)
```

Requests a protected route with authentication and asserts access is allowed.

### `TestHealthEndpoints` — class · line 416

```
class TestHealthEndpoints
```

Groups acceptance tests for application and API health endpoints.

#### `TestHealthEndpoints.test_health_check` — method · line 419

```
def test_health_check(self, test_client: TestClient)
```

Requests the health endpoint and checks its response.

#### `TestHealthEndpoints.test_api_health_check` — method · line 426

```
def test_api_health_check(self, test_client: TestClient)
```

Requests the API health endpoint and checks its response.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)
- [backend/app/seed.py](/files/backend/app/seed.py.md)

Libraries: `pytest`, `datetime`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
