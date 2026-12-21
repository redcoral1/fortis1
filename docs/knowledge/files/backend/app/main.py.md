---
type: Source File
title: backend/app/main.py
description: This file configures the FastAPI application, initializes database schema and seed data, exposes health checks, and serves the frontend static application.
resource: backend/app/main.py
tags:
- python
- application-entry-point
role: Application entry point
language: python
lines: 997
symbols: 34
source_sha256: 2d9d2b9c2d1be2c9a9dd5cbbeaf2f28625de9e0466ded7901c444fc7b033f71e
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

This file configures the FastAPI application, initializes database schema and seed data, exposes health checks, and serves the frontend static application.

# Functions and classes

### `_agentic_unify_metadata` — function · line 33

```
def _agentic_unify_metadata()
```

This function copies tables from SQLAlchemy metadata objects found in loaded `app` modules into `Base.metadata` when their table keys are not already present.

### `_agentic_type_family` — function · line 60

```
def _agentic_type_family(_type)
```

This function maps a SQLAlchemy type to a broad `uuid`, `integer`, `text`, or fallback type-name category.

### `_agentic_key_type_mismatches` — function · line 75

```
def _agentic_key_type_mismatches(_tables)
```

This function returns descriptions of foreign keys whose column and referenced-column types belong to different broad type categories.

### `_agentic_drop_drifted_tables` — function · line 91

```
def _agentic_drop_drifted_tables(_log, _tables)
```

In a PostgreSQL QA run, this function drops existing tables whose primary-key or foreign-key column types differ from the model definitions.

### `_agentic_create_each` — function · line 126

```
def _agentic_create_each(_log, _tables)
```

This function attempts to create the supplied SQLAlchemy tables, first as a batch and then individually if batch creation fails, logging table failures.

### `_agentic_create_tables_safely` — function · line 160

```
def _agentic_create_tables_safely()
```

This function safely prepares and creates the application's SQLAlchemy tables while logging schema-creation problems rather than letting them crash startup.

### `_ensure_additive_schema_updates` — function · line 205

```
def _ensure_additive_schema_updates()
```

This function applies additive database schema updates needed by the application without removing existing data.

### `_agentic_additive_schema_updates_unsafe` — function · line 215

```
def _agentic_additive_schema_updates_unsafe()
```

This function performs the application's additive schema changes using database operations that may fail if the existing schema is incompatible.

### `lifespan` — function · line 262

```
async def lifespan(app: FastAPI)
```

This FastAPI lifespan handler performs application startup initialization and shutdown handling for the database-backed application.

### `health_check` — API endpoint · line 324

```
async def health_check()
```

This endpoint returns a basic health response for the application.

### `api_health_check` — API endpoint · line 330

```
async def api_health_check()
```

This endpoint returns a health response for the API.

### `global_exception_handler` — function · line 336

```
async def global_exception_handler(request: Request, exc: Exception)
```

This exception handler converts an unhandled request exception into a JSON error response.

### `_spa_media_type` — function · line 370

```
def _spa_media_type(path)
```

This function selects a response media type for a frontend static file based on its filename.

### `_spa_file_response` — function · line 374

```
def _spa_file_response(path)
```

This function builds a response serving a frontend static file with the media type selected for that file.

### `_spa_find_static_dir` — function · line 379

```
def _spa_find_static_dir() -> _SpaPath
```

This function searches for and returns the frontend static directory available to the application.

### `_agentic_spa_root` — API endpoint · line 401

```
async def _agentic_spa_root()
```

This endpoint serves the frontend application's root page.

### `_agentic_spa_fallback` — API endpoint · line 409

```
async def _agentic_spa_fallback(full_path: str)
```

This endpoint serves the frontend application for paths that do not match an API route, supporting client-side routing.

### `_agentic_bootstrap_tables` — function · line 440

```
def _agentic_bootstrap_tables() -> None
```

This function initializes required database tables for the application's bootstrap or recovery path.

### `_agentic_fill_label` — function · line 525

```
def _agentic_fill_label(_text)
```

This function derives a readable label for a database entity or field used when generating fill data.

### `_agentic_fill_entity` — function · line 529

```
def _agentic_fill_entity(_table_name)
```

This function identifies the entity associated with a database table or column for fill-data generation.

### `_agentic_fill_hint` — function · line 541

```
def _agentic_fill_hint(_table_name, _column_name)
```

This function derives a fill-data hint from a table or column's name and metadata.

### `_agentic_fill_check_sql` — function · line 552

```
def _agentic_fill_check_sql(_table, _column)
```

This function builds SQL-related information for a column's check constraint during fill-data generation.

### `_agentic_fill_check_values` — function · line 569

```
def _agentic_fill_check_values(_table, _column)
```

This function extracts allowed values from a column check constraint for fill-data generation.

### `_agentic_fill_check_bounds` — function · line 583

```
def _agentic_fill_check_bounds(_table, _column)
```

This function extracts numeric bounds from a column check constraint for fill-data generation.

### `_agentic_fill_number` — function · line 608

```
def _agentic_fill_number(_type, _name, _index, _hint)
```

This function generates a numeric fill value using a column's metadata and constraints.

### `_agentic_fill_text` — function · line 634

```
def _agentic_fill_text(_table, _column, _index, _hint)
```

This function generates a text fill value using a column's name, entity, and constraints.

### `_agentic_fill_value` — function · line 680

```
def _agentic_fill_value(_table, _column, _index, _lookup)
```

This function selects a fill value for a column based on its type, name, and schema constraints.

### `_agentic_fill_auto_pk` — function · line 754

```
def _agentic_fill_auto_pk(_table)
```

This function determines a primary-key value suitable for filling a table when an automatic value is unavailable.

### `_agentic_fill_rejected_columns` — function · line 763

```
def _agentic_fill_rejected_columns(_table, _message)
```

This function identifies columns rejected during a fill attempt so later attempts can omit or change them.

### `_agentic_fill_next_id` — function · line 783

```
def _agentic_fill_next_id(_column)
```

This function calculates the next identifier to use when generating fill data for a table.

### `_agentic_fill_vary` — function · line 790

```
def _agentic_fill_vary(_table, _column, _value, _index, _attempt, _lookup)
```

This function varies generated fill values across attempts so repeated inserts can satisfy table constraints.

### `_agentic_fill_repair` — function · line 821

```
def _agentic_fill_repair(_table, _auto, _row, _index, _attempt, _exc, _lookup)
```

This function repairs generated row values after a database insert rejects them.

### `_agentic_fill_insert` — function · line 848

```
def _agentic_fill_insert(_table, _auto, _rows, _lookup)
```

This function attempts to insert generated fill data into a database table.

### `_agentic_fill_empty_tables` — function · line 876

```
def _agentic_fill_empty_tables()
```

This function attempts to populate empty database tables with generated rows that satisfy their schema constraints.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/seed.py](/files/backend/app/seed.py.md)
- [backend/app/api/auth.py](/files/backend/app/api/auth.py.md)
- [backend/app/api/search.py](/files/backend/app/api/search.py.md)
- [backend/app/api/personalization.py](/files/backend/app/api/personalization.py.md)
- [backend/app/api/notifications.py](/files/backend/app/api/notifications.py.md)
- [backend/app/api/preferences.py](/files/backend/app/api/preferences.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `logging`, `contextlib`, `datetime`, `fastapi`, `fastapi.middleware.cors`, `fastapi.responses`, `mimetypes`, `pathlib`

# Related

- [Architecture overview](/architecture.md)
