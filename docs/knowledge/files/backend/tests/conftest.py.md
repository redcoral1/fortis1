---
type: Source File
title: backend/tests/conftest.py
description: Configures backend pytest fixtures and hooks for app startup, database setup and reset, and test-client and database-session access.
resource: backend/tests/conftest.py
tags:
- python
- tests
role: Tests
language: python
lines: 277
symbols: 17
source_sha256: 0d44e3761e4159d499eb73b139b480e87d380c5c11d71acc817378076d496790
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Configures backend pytest fixtures and hooks for app startup, database setup and reset, and test-client and database-session access.

# Functions and classes

### `_require_app` — function · line 63

```
def _require_app()
```

Returns the imported FastAPI app or raises a RuntimeError containing the import failure if the app is unavailable.

### `_postgres_length_checks` — function · line 69

```
def _postgres_length_checks()
```

Adds named database CHECK constraints for bounded String columns so SQLite tests can detect values that exceed PostgreSQL column lengths.

### `_fresh_tables` — function · line 91

```
def _fresh_tables()
```

On a file-backed or in-memory SQLite engine, disposes connections and attempts to drop and recreate model tables; it leaves non-SQLite databases untouched.

### `_TestTimeout` — class · line 117

```
class _TestTimeout(Exception)
```

Defines the exception raised when an enabled per-test timeout expires.

### `_time_limited` — function · line 121

```
def _time_limited(phase)
```

Builds a pytest hook wrapper for a test phase that raises _TestTimeout after the configured alarm duration when SIGALRM is available.

### `_sqlite_file` — function · line 162

```
def _sqlite_file()
```

Returns the app's file-backed SQLite database path, or None for non-SQLite, in-memory, or URI databases.

### `_copy_sqlite` — function · line 172

```
def _copy_sqlite(source, target)
```

Copies a SQLite database file between paths for test database preservation or restoration.

### `_agentic_startup_state` — function · line 187

```
def _agentic_startup_state(tmp_path_factory)
```

Tracks application startup state used by the test setup and client fixtures.

### `_agentic_fresh_tables` — function · line 222

```
def _agentic_fresh_tables()
```

Provides setup that recreates fresh SQLite tables for the test database.

### `_client` — function · line 233

```
def _client()
```

Creates and provides a TestClient for the imported FastAPI app with the fixture's startup handling.

### `client` — function · line 241

```
def client()
```

Provides the shared test client for API requests.

### `test_client` — function · line 246

```
def test_client()
```

Provides a TestClient alias for tests that request that fixture name.

### `_session` — function · line 250

```
def _session()
```

Creates a database session from the configured application session factory for test use.

### `db` — function · line 261

```
def db()
```

Provides a database session fixture for tests.

### `db_session` — function · line 266

```
def db_session()
```

Provides a database session fixture under the db_session name.

### `session` — function · line 271

```
def session()
```

Provides a database session fixture under the session name.

### `override_get_db` — function · line 275

```
def override_get_db()
```

Overrides the application's get_db dependency so API requests use the test database session.

# Dependencies

Libraries: `importlib`, `os`, `signal`, `sys`, `threading`, `pathlib`, `pytest`

# Related

- [Architecture overview](/architecture.md)
