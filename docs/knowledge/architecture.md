---
type: Architecture
title: Fortis1 architecture
description: Stack, components, API, data model, screens and file map of Fortis1.
tags:
- architecture
- overview
stack:
- FastAPI
- SQLAlchemy
- Pydantic
- pandas
- React
- Vite
- axios
- React Router
- Recharts
- Docker
- PostgreSQL
files_documented: 62
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Overview

Fortis1 has 62 documented source files built with FastAPI, SQLAlchemy, Pydantic, pandas, React, Vite, axios, React Router, Recharts, Docker, PostgreSQL.

Start here, then open a file's doc for every function in it. Each doc links back to its source path; read the source only when the doc is not enough.

# Components

| Part | Files | Entry points |
|------|-------|--------------|
| `(repository root)` | 1 | - |
| `backend` | 35 | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| `frontend` | 26 | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md), [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) |

# API endpoints

| Method | Path | File |
|--------|------|------|
| GET | `/` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| POST | `/api/auth/login` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/logout` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/confirm` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/password-reset/request` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/refresh` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| POST | `/api/auth/signup` | [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) |
| GET | `/api/consent` | [`backend/app/api/personalization.py`](/files/backend/app/api/personalization.py.md) |
| PUT | `/api/consent` | [`backend/app/api/personalization.py`](/files/backend/app/api/personalization.py.md) |
| GET | `/api/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/api/home` | [`backend/app/api/personalization.py`](/files/backend/app/api/personalization.py.md) |
| GET | `/api/notifications` | [`backend/app/api/notifications.py`](/files/backend/app/api/notifications.py.md) |
| POST | `/api/personalization/events` | [`backend/app/api/personalization.py`](/files/backend/app/api/personalization.py.md) |
| GET | `/api/preferences` | [`backend/app/api/personalization.py`](/files/backend/app/api/personalization.py.md) |
| GET | `/api/preferences` | [`backend/app/api/preferences.py`](/files/backend/app/api/preferences.py.md) |
| PUT | `/api/preferences` | [`backend/app/api/personalization.py`](/files/backend/app/api/personalization.py.md) |
| PUT | `/api/preferences` | [`backend/app/api/preferences.py`](/files/backend/app/api/preferences.py.md) |
| GET | `/api/search` | [`backend/app/api/search.py`](/files/backend/app/api/search.py.md) |
| POST | `/api/search/{search_id}/clicks` | [`backend/app/api/search.py`](/files/backend/app/api/search.py.md) |
| GET | `/health` | [`backend/app/main.py`](/files/backend/app/main.py.md) |
| GET | `/{full_path:path}` | [`backend/app/main.py`](/files/backend/app/main.py.md) |

# Data model

| Table | Model | Columns | File |
|-------|-------|---------|------|
| `fortis_appointments` | `Appointment` | id, user_id, unique_customer_id, doctor_id, specialty_id, unit_id, appointment_at, status, is_health_checkup, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_audience_cohorts` | `AudienceCohort` | id, name, rule_type, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_blogs` | `Blog` | id, title, summary, topic, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_bookings` | `Booking` | id, user_id, unique_customer_id, doctor_id, service_id, unit_id, status, created_at, is_health_checkup, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_clickstream_events` | `ClickstreamEvent` | id, user_id, search_history_id, event_type, entity_type, entity_id, created_at, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_clusters` | `Cluster` | id, name, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_consents` | `Consent` | id, user_id, personalization_allowed, notification_targeting_allowed, updated_at | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_demographics` | `Demographic` | id, user_id, age_band, city, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_doctors` | `Doctor` | id, name, specialty_id, unit_id, designation, search_terms, online_consultation, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_engagement_events` | `EngagementEvent` | id, user_id, event_type, occurred_at, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_health_records` | `HealthRecord` | id, user_id, record_type, status, available_at, created_at, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_health_tips` | `HealthTip` | id, title, body, topic, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_locations` | `Location` | id, name, city, state, country, latitude, longitude, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_notifications` | `Notification` | id, user_id, cohort_id, category, message, status, created_at, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_packages` | `Package` | id, name, description, specialty_id, unit_id, search_terms, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_password_reset_tokens` | `PasswordResetToken` | id, user_id, token_hash, expires_at, used_at, created_at | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_personas` | `Persona` | id, user_id, persona_type, derived_at, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_preferences` | `Preference` | id, user_id, preferred_unit_id, online_consultation_preferred, updated_at | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_recommendations` | `Recommendation` | id, user_id, entity_type, entity_id, reason, created_at, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_refresh_tokens` | `RefreshToken` | id, user_id, token_hash, expires_at, revoked_at, created_at | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_search_history` | `SearchHistory` | id, user_id, query_text, preferred_unit_id, created_at, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_services` | `Service` | id, name, description, specialty_id, unit_id, search_terms, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_specialties` | `Specialty` | id, name, synonyms, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_units` | `Unit` | id, name, location_id, cluster_id, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_users` | `User` | id, email, password_hash, role, unique_customer_id, is_sample, created_at, last_active_at | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |
| `fortis_videos` | `Video` | id, title, summary, topic, is_sample | [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) |

# Screens

| URL | Component | File |
|-----|-----------|------|
| `/login` | `LoginRoute` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `/signup` | `SignupRoute` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |
| `/password-reset` | `PasswordResetPage` | [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) |
| `search` | `SearchPage` | [`frontend/src/pages/SearchPage.jsx`](/files/frontend/src/pages/SearchPage.jsx.md) |
| `consent` | `ConsentPage` | [`frontend/src/pages/ConsentPage.jsx`](/files/frontend/src/pages/ConsentPage.jsx.md) |
| `notifications` | `NotificationsPage` | [`frontend/src/pages/NotificationsPage.jsx`](/files/frontend/src/pages/NotificationsPage.jsx.md) |
| `*` | `Navigate` | [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) |

# File map

Every documented file, grouped by folder: path, role and a short description.

## Repository root

| File | Role | Description |
|------|------|-------------|
| [`Dockerfile`](/files/Dockerfile.md) | Container build | Builds the container image from node:20-slim, python:3.11-slim; starts with ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "3000"]. |

## `backend/`

| File | Role | Description |
|------|------|-------------|
| [`backend/.env.example`](/files/backend/.env.example.md) | Configuration | Configuration with keys: DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD, AWS_REGION, BEDROCK_MODEL_ID, JWT_SECRET, TESTING, ENVIRONMENT. |
| [`backend/requirements.txt`](/files/backend/requirements.txt.md) | Python dependencies | Python packages: fastapi, uvicorn, pydantic, pydantic-settings, sqlalchemy, alembic, psycopg2-binary, python-multipart, python-dotenv, httpx, boto3, passlib,… |
| [`backend/secretsmanager.py`](/files/backend/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |

## `backend/app/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/__init__.py`](/files/backend/app/__init__.py.md) | Python module | Package init. |
| [`backend/app/agentic_db_schema.py`](/files/backend/app/agentic_db_schema.py.md) | Python module | Python module (agentic_db_schema.py). |
| [`backend/app/database.py`](/files/backend/app/database.py.md) | Database connection | Configures the SQLAlchemy database engine, session factory, model base, and request-scoped database session dependency. |
| [`backend/app/main.py`](/files/backend/app/main.py.md) | Application entry point | This file configures the FastAPI application, initializes database schema and seed data, exposes health checks, and serves the frontend static application. |
| [`backend/app/secretsmanager.py`](/files/backend/app/secretsmanager.py.md) | Python module | Python module: `_sanitize_db_url`, `get_secret`, `get_bedrock_model_id`, `get_aws_region` and 1 more. |
| [`backend/app/seed.py`](/files/backend/app/seed.py.md) | Seed data | Seed data: `generate_unique_customer_id`, `seed_clusters`, `seed_locations`, `seed_units` and 11 more. |

## `backend/app/api/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/api/__init__.py`](/files/backend/app/api/__init__.py.md) | Python module | Package init. |
| [`backend/app/api/auth.py`](/files/backend/app/api/auth.py.md) | API routes | This file defines authentication endpoints and dependencies for user identity, role checks, token sessions, and password recovery. |
| [`backend/app/api/notifications.py`](/files/backend/app/api/notifications.py.md) | API routes | This file provides an authenticated API route for listing a user's notification history and candidates. |
| [`backend/app/api/personalization.py`](/files/backend/app/api/personalization.py.md) | API routes | This file defines authenticated API routes for consent, user preferences, personalized home content, and personalization events. |
| [`backend/app/api/preferences.py`](/files/backend/app/api/preferences.py.md) | API routes | This file provides authenticated API routes for reading and updating a user's preferred unit and online-consultation setting. |
| [`backend/app/api/search.py`](/files/backend/app/api/search.py.md) | API routes | This file defines API routes for searching catalog and sample content and recording authenticated users' result clicks. |

## `backend/app/models/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/models/__init__.py`](/files/backend/app/models/__init__.py.md) | Database models | Re-exports the domain database models from the models package. |
| [`backend/app/models/domain.py`](/files/backend/app/models/domain.py.md) | Database models | Defines SQLAlchemy database models for Fortis accounts, catalog content, user activity, personalization, and notifications. |

## `backend/app/schemas/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/schemas/__init__.py`](/files/backend/app/schemas/__init__.py.md) | Request/response schemas | Marks the schemas directory as a Python package. |
| [`backend/app/schemas/auth.py`](/files/backend/app/schemas/auth.py.md) | Request/response schemas | Defines Pydantic request and response schemas for signup, login, password reset, authentication, and validation errors. |
| [`backend/app/schemas/personalization.py`](/files/backend/app/schemas/personalization.py.md) | Request/response schemas | Defines Pydantic request and response schemas for personalization consent, preferences, home content, events, and notifications. |
| [`backend/app/schemas/search.py`](/files/backend/app/schemas/search.py.md) | Request/response schemas | Defines Pydantic request and response schemas for grouped search results and result-click events. |

## `backend/app/services/`

| File | Role | Description |
|------|------|-------------|
| [`backend/app/services/__init__.py`](/files/backend/app/services/__init__.py.md) | Business logic (service) | Marks the services directory as a Python package. |
| [`backend/app/services/auth.py`](/files/backend/app/services/auth.py.md) | Business logic (service) | Provides password hashing, access and refresh token management, user lookup and creation, password-reset token handling, and user activity updates. |
| [`backend/app/services/bedrock.py`](/files/backend/app/services/bedrock.py.md) | Business logic (service) | Provides PII screening and Bedrock-based assistance for interpreting healthcare search queries. |
| [`backend/app/services/metrics.py`](/files/backend/app/services/metrics.py.md) | Business logic (service) | Emits search, result-click, and Bedrock-call metrics to CloudWatch in production or logs them in test mode, and provides a timer for search latency. |
| [`backend/app/services/personalization.py`](/files/backend/app/services/personalization.py.md) | Business logic (service) | Reads consent and preference data, classifies user personas, builds personalized recommendations and home content, and processes events related to… |
| [`backend/app/services/search.py`](/files/backend/app/services/search.py.md) | Business logic (service) | Implements health-care search across doctors, specialties, services, packages, blogs, and videos, including query expansion, result metrics, and click… |

## `backend/tests/`

| File | Role | Description |
|------|------|-------------|
| [`backend/tests/__init__.py`](/files/backend/tests/__init__.py.md) | Tests | Package init. |
| [`backend/tests/conftest.py`](/files/backend/tests/conftest.py.md) | Tests | Configures backend pytest fixtures and hooks for app startup, database setup and reset, and test-client and database-session access. |
| [`backend/tests/test_acceptance_journeys.py`](/files/backend/tests/test_acceptance_journeys.py.md) | Tests | Exercises end-to-end API journeys for authentication, search, consent and personalization, protected routes, and health checks. |
| [`backend/tests/test_auth.py`](/files/backend/tests/test_auth.py.md) | Tests | Tests authentication service functions and HTTP endpoints for password hashing, access and refresh tokens, user management, and password resets. |
| [`backend/tests/test_personalization.py`](/files/backend/tests/test_personalization.py.md) | Tests | Tests personalization services for consent, preferences, personas, recommendations, event processing, and notifications. |
| [`backend/tests/test_search.py`](/files/backend/tests/test_search.py.md) | Tests | Tests search-service behavior for typo correction, query terms, catalog searches, and related search fixtures. |
| [`backend/tests/test_seed.py`](/files/backend/tests/test_seed.py.md) | Tests | Tests that mock-data seeding is repeatable and supplies valid, related sample records for application features. |
| [`backend/tests/test_zz_api_smoke.py`](/files/backend/tests/test_zz_api_smoke.py.md) | Tests | API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE). |

## `frontend/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/index.html`](/files/frontend/index.html.md) | HTML page | HTML page titled "Fortis1". |
| [`frontend/package.json`](/files/frontend/package.json.md) | Node package manifest | Package `fortis1-frontend` v1.0.0; dependencies: axios, react, react-dom, react-router-dom, recharts; scripts: dev, build, test |
| [`frontend/vite.config.js`](/files/frontend/vite.config.js.md) | Build/tool configuration | Build/tool configuration (vite.config.js). |

## `frontend/scripts/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/scripts/agentic-syntax-check.cjs`](/files/frontend/scripts/agentic-syntax-check.cjs.md) | Script | Script (agentic-syntax-check.cjs). |

## `frontend/src/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/App.jsx`](/files/frontend/src/App.jsx.md) | App shell and routing | Sets up Fortis1 authentication context, shared page shells, and browser routes for public and signed-in screens. |
| [`frontend/src/App.smoke.test.jsx`](/files/frontend/src/App.smoke.test.jsx.md) | Tests | Render smoke test (generated by the pipeline — deterministic). |
| [`frontend/src/App.test.jsx`](/files/frontend/src/App.test.jsx.md) | Tests | Tests (App.test.jsx). |
| [`frontend/src/acceptance.test.jsx`](/files/frontend/src/acceptance.test.jsx.md) | Tests | Tests (acceptance.test.jsx). |
| [`frontend/src/agentic-base.css`](/files/frontend/src/agentic-base.css.md) | Stylesheet | Styles. |
| [`frontend/src/main.jsx`](/files/frontend/src/main.jsx.md) | Frontend entry point | Frontend entry point (main.jsx). |

## `frontend/src/auth/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/auth/AuthContext.jsx`](/files/frontend/src/auth/AuthContext.jsx.md) | UI component | Provides React authentication state and actions to components throughout the application. |
| [`frontend/src/auth/ProtectedRoute.jsx`](/files/frontend/src/auth/ProtectedRoute.jsx.md) | UI component | Restricts a route to authenticated users, showing a session-checking state while authentication is loading. |

## `frontend/src/components/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/components/SampleDataLabel.jsx`](/files/frontend/src/components/SampleDataLabel.jsx.md) | UI component | Displays a label identifying sample data in the interface. |
| [`frontend/src/components/SearchResults.jsx`](/files/frontend/src/components/SearchResults.jsx.md) | UI component | Renders grouped search results for doctors, specialties, services, packages, articles, and videos. |

## `frontend/src/pages/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/pages/ConsentPage.jsx`](/files/frontend/src/pages/ConsentPage.jsx.md) | Page (screen) | Renders a screen for viewing and saving account consent and search preferences. |
| [`frontend/src/pages/HomePage.jsx`](/files/frontend/src/pages/HomePage.jsx.md) | Page (screen) | Renders the home screen using content and personalization data fetched from the home API. |
| [`frontend/src/pages/LoginPage.jsx`](/files/frontend/src/pages/LoginPage.jsx.md) | Page (screen) | Renders the login screen and authenticates users with their email address and password. |
| [`frontend/src/pages/NotificationsPage.jsx`](/files/frontend/src/pages/NotificationsPage.jsx.md) | Page (screen) | Renders notification history from the notifications API, including loading, error, empty, and populated states. |
| [`frontend/src/pages/PasswordResetPage.jsx`](/files/frontend/src/pages/PasswordResetPage.jsx.md) | Page (screen) | Renders a screen for requesting password-reset instructions or setting a new password with a reset token. |
| [`frontend/src/pages/SearchPage.jsx`](/files/frontend/src/pages/SearchPage.jsx.md) | Page (screen) | Renders a catalog search screen for care services and health content, including preferred-unit settings and result-click tracking. |
| [`frontend/src/pages/SignupPage.jsx`](/files/frontend/src/pages/SignupPage.jsx.md) | Page (screen) | Renders the account-creation screen and signs users up with an email address and password. |

## `frontend/src/services/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/services/api.contract.test.jsx`](/files/frontend/src/services/api.contract.test.jsx.md) | API client | Tests that the authentication API client sends signup, login, refresh, and password-reset requests to their contracted routes. |
| [`frontend/src/services/api.js`](/files/frontend/src/services/api.js.md) | API client | Provides API endpoint functions and shared authentication-aware fetch handling for the frontend. |
| [`frontend/src/services/http.js`](/files/frontend/src/services/http.js.md) | API client | Provides a shared JSON-oriented fetch helper that builds API URLs and reports readable request errors. |

## `frontend/src/styles/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/styles/app.css`](/files/frontend/src/styles/app.css.md) | Stylesheet | Styles for .app-shell, .site-header, .header-inner, .brand, .brand-mark, .brand-name, .site-nav, .nav-link. |

## `frontend/src/test/`

| File | Role | Description |
|------|------|-------------|
| [`frontend/src/test/setup.js`](/files/frontend/src/test/setup.js.md) | Script | Script (setup.js). |
