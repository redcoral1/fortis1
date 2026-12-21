---
type: Source File
title: backend/app/services/search.py
description: Implements health-care search across doctors, specialties, services, packages, blogs, and videos, including query expansion, result metrics, and click recording.
resource: backend/app/services/search.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 704
symbols: 10
source_sha256: 2ebd8d3cb7ba3ab4c8b692df12f184992e9771b5a0604588214436384c64f9da
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Implements health-care search across doctors, specialties, services, packages, blogs, and videos, including query expansion, result metrics, and click recording.

# Functions and classes

### `correct_typos` — function · line 138

```
def correct_typos(query: str) -> str
```

correct_typos(query) returns the query with recognized spelling errors replaced using the configured correction map.

### `get_search_terms` — function · line 166

```
def get_search_terms(query: str) -> List[str]
```

get_search_terms(query) returns search terms derived from the query, including configured typo corrections and semantic associations.

### `search_doctors` — function · line 206

```
def search_doctors(db: Session, search_terms: List[str], preferred_unit_id: Optional[int]=None, user_id: Optional[int]=None) -> List[dict]
```

search_doctors(db, query, ...) searches doctor records using the supplied query and returns matching doctors.

### `search_specialties` — function · line 316

```
def search_specialties(db: Session, search_terms: List[str]) -> List[dict]
```

search_specialties(db, query, ...) searches specialty records using the supplied query and returns matching specialties.

### `search_services` — function · line 362

```
def search_services(db: Session, search_terms: List[str], preferred_unit_id: Optional[int]=None) -> List[dict]
```

search_services(db, query, ...) searches service records using the supplied query and returns matching services.

### `search_packages` — function · line 429

```
def search_packages(db: Session, search_terms: List[str], preferred_unit_id: Optional[int]=None) -> List[dict]
```

search_packages(db, query, ...) searches package records using the supplied query and returns matching packages.

### `search_blogs` — function · line 496

```
def search_blogs(db: Session, search_terms: List[str]) -> List[dict]
```

search_blogs(db, query, ...) searches blog records using the supplied query and returns matching blogs.

### `search_videos` — function · line 543

```
def search_videos(db: Session, search_terms: List[str]) -> List[dict]
```

search_videos(db, query, ...) searches video records using the supplied query and returns matching videos.

### `perform_search` — function · line 590

```
def perform_search(db: Session, query: str, preferred_unit_id: Optional[int]=None, include_content: bool=True, user_id: Optional[int]=None) -> Tuple[Optional[int], dict, bool]
```

perform_search(db, query, ...) runs the search across supported result types and returns the search response.

### `record_click` — function · line 660

```
def record_click(db: Session, search_id: int, user_id: int, entity_type: str, entity_id: int) -> ClickstreamEvent
```

record_click(db, ...) records a click on a search result and emits a result-click metric.

# Dependencies

Project files this file uses:

- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/services/bedrock.py](/files/backend/app/services/bedrock.py.md)
- [backend/app/services/metrics.py](/files/backend/app/services/metrics.py.md)

Libraries: `logging`, `re`, `time`, `typing`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
