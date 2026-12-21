# backend/tests/

* [__init__.py](/files/backend/tests/__init__.py.md) - Package init.
* [conftest.py](/files/backend/tests/conftest.py.md) - Configures backend pytest fixtures and hooks for app startup, database setup and reset, and test-client and database-session access.
* [test_acceptance_journeys.py](/files/backend/tests/test_acceptance_journeys.py.md) - Exercises end-to-end API journeys for authentication, search, consent and personalization, protected routes, and health checks.
* [test_auth.py](/files/backend/tests/test_auth.py.md) - Tests authentication service functions and HTTP endpoints for password hashing, access and refresh tokens, user management, and password resets.
* [test_personalization.py](/files/backend/tests/test_personalization.py.md) - Tests personalization services for consent, preferences, personas, recommendations, event processing, and notifications.
* [test_search.py](/files/backend/tests/test_search.py.md) - Tests search-service behavior for typo correction, query terms, catalog searches, and related search fixtures.
* [test_seed.py](/files/backend/tests/test_seed.py.md) - Tests that mock-data seeding is repeatable and supplies valid, related sample records for application features.
* [test_zz_api_smoke.py](/files/backend/tests/test_zz_api_smoke.py.md) - API smoke tests, written by the pipeline (AGENTIC_SDLC_API_SMOKE).
