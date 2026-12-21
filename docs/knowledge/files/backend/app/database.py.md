---
type: Source File
title: backend/app/database.py
description: Configures the SQLAlchemy database engine, session factory, model base, and request-scoped database session dependency.
resource: backend/app/database.py
tags:
- python
- database-connection
role: Database connection
language: python
lines: 117
symbols: 2
source_sha256: 7a9d663c6893ab9fa6775086ef273f6331a8121915813942f12e6092e1cf8bad
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Configures the SQLAlchemy database engine, session factory, model base, and request-scoped database session dependency.

# Functions and classes

### `_agentic_coerce_fk_ids` — function · line 48

```
def _agentic_coerce_fk_ids(session, _flush_context, _instances)
```

Before a SQLAlchemy session flush, inspects new and dirty objects and replaces non-scalar values assigned to foreign-key columns with their object IDs when available; it returns nothing.

### `get_db` — function · line 78

```
def get_db()
```

Creates a SQLAlchemy session, yields it to the caller, and closes it when the caller finishes.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)
- [backend/app/agentic_db_schema.py](/files/backend/app/agentic_db_schema.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
