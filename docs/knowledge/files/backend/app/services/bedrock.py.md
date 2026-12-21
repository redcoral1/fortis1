---
type: Source File
title: backend/app/services/bedrock.py
description: Provides PII screening and Bedrock-based assistance for interpreting healthcare search queries.
resource: backend/app/services/bedrock.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 138
symbols: 3
source_sha256: 243f43d2889d402adf9fe5836de278ae22fd5989183c653ee9aa7e20fbda68d2
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Provides PII screening and Bedrock-based assistance for interpreting healthcare search queries.

# Functions and classes

### `screen_pii` — function · line 34

```
def screen_pii(text: str) -> str
```

Takes text and returns a copy with matches for the configured email, phone, Aadhaar, PAN, credit-card, birth-date, and patient-record patterns replaced by `[REDACTED]`.

### `semantic_search_assist` — function · line 49

```
def semantic_search_assist(query: str) -> Optional[str]
```

Takes a search query, truncates it to 500 characters, screens it for PII, and asks the configured Bedrock model for a medical specialty; returns the model's text or `None` if the query is empty or the call yields no usable result or fails.

### `get_semantic_associations` — function · line 120

```
def get_semantic_associations(query: str) -> list[str]
```

Takes a search query, calls `semantic_search_assist`, and returns up to five non-empty comma-separated terms from its result, or an empty list.

# Dependencies

Project files this file uses:

- [backend/secretsmanager.py](/files/backend/secretsmanager.py.md)

Libraries: `logging`, `re`, `typing`, `boto3`, `botocore.exceptions`

# Related

- [Architecture overview](/architecture.md)
