---
type: Source File
title: backend/app/schemas/search.py
description: Defines Pydantic request and response schemas for grouped search results and result-click events.
resource: backend/app/schemas/search.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 128
symbols: 10
source_sha256: 45e90b2c3b6ab00e9fcc9e042bbc610bb8817c41d261cc34661f39efc5b91787
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for grouped search results and result-click events.

# Functions and classes

### `_agentic_lenient_value` — function · line 12

```
def _agentic_lenient_value(cls, name, value)
```

Takes a model class, field name, and value, and converts certain database values to the declared field type, including numbers or dates to strings, numeric values to integers, datetimes to dates, and JSON strings to lists or dictionaries; otherwise it returns the value unchanged.

### `SearchItem` — class · line 59

```
class SearchItem(BaseModel)
```

Defines a search result with optional ID, name, category, description, location, unit, designation, and sample-data flag.

#### `SearchItem._agentic_lenient` — method · line 73

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `SearchItem` field.

### `SearchGroups` — class · line 77

```
class SearchGroups(BaseModel)
```

Defines search results grouped into doctor, specialty, service, package, blog, and video lists.

#### `SearchGroups._agentic_lenient` — method · line 89

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `SearchGroups` field.

### `SearchResponse` — class · line 93

```
class SearchResponse(BaseModel)
```

Defines a search-endpoint response with optional search ID, query, grouped results, and sample-data flag.

#### `SearchResponse._agentic_lenient` — method · line 103

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `SearchResponse` field.

### `ClickRequest` — class · line 107

```
class ClickRequest(BaseModel)
```

Validates a result-click request with an entity type from the supported search categories and an entity ID of at least 1.

### `ClickResponse` — class · line 114

```
class ClickResponse(BaseModel)
```

Defines a recorded-click response with optional click ID, search ID, `click` event type, entity type, and entity ID.

#### `ClickResponse._agentic_lenient` — method · line 126

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `ClickResponse` field.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`

# Related

- [Architecture overview](/architecture.md)
