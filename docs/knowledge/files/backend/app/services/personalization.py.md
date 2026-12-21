---
type: Source File
title: backend/app/services/personalization.py
description: Reads consent and preference data, classifies user personas, builds personalized recommendations and home content, and processes events related to notifications.
resource: backend/app/services/personalization.py
tags:
- python
- business-logic-service
role: Business logic (service)
language: python
lines: 560
symbols: 14
source_sha256: d7ae9d947ab22765c810e8b6eb0668f78eaac5078672a0bc788ecf7ae38ccab6
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Reads consent and preference data, classifies user personas, builds personalized recommendations and home content, and processes events related to notifications.

# Functions and classes

### `get_user_consent` — function · line 58

```
def get_user_consent(db: Session, user_id: int) -> Optional[Consent]
```

get_user_consent(db, user_id) returns the user's consent record, or None if none exists.

### `get_user_preference` — function · line 71

```
def get_user_preference(db: Session, user_id: int) -> Optional[Preference]
```

get_user_preference(db, user_id) returns the user's preference record, or None if none exists.

### `get_user_persona` — function · line 84

```
def get_user_persona(db: Session, user_id: int) -> Optional[Persona]
```

get_user_persona(db, user_id) returns the user's current persona record, or None if none exists.

### `classify_persona` — function · line 97

```
def classify_persona(db: Session, user_id: int) -> Optional[str]
```

classify_persona(db, user_id) returns a persona type based on consent and the user's activity, or None if personalization consent is absent or no classification rule matches.

### `update_persona` — function · line 170

```
def update_persona(db: Session, user_id: int) -> Optional[Persona]
```

update_persona(db, user_id) creates or updates the user's persona from their activity classification and returns the persona record, or None if there is no classification.

### `get_recommendations_for_user` — function · line 203

```
def get_recommendations_for_user(db: Session, user_id: int, limit: int=5) -> List[Recommendation]
```

get_recommendations_for_user(db, user_id, limit=5) returns recommendation records for the specified user, limited by the supplied count.

### `create_recommendation` — function · line 227

```
def create_recommendation(db: Session, user_id: int, entity_type: str, entity_id: int, reason: str) -> Recommendation
```

create_recommendation(db, ...) creates a recommendation record using the supplied recommendation data and returns the created record.

### `process_booking_incomplete` — function · line 259

```
def process_booking_incomplete(db: Session, user_id: int, booking_id: int) -> Tuple[List[Recommendation], List[Notification]]
```

process_booking_incomplete(db, ...) processes an incomplete-booking event for personalization and notification handling.

### `process_booking_cancelled` — function · line 321

```
def process_booking_cancelled(db: Session, user_id: int, booking_id: int) -> Tuple[List[Recommendation], List[Notification]]
```

process_booking_cancelled(db, ...) processes a cancelled-booking event for personalization and notification handling.

### `process_report_available` — function · line 360

```
def process_report_available(db: Session, user_id: int, health_record_id: int) -> Tuple[List[Recommendation], List[Notification]]
```

process_report_available(db, ...) processes an available-report event for personalization and notification handling.

### `process_repeated_unit_use` — function · line 404

```
def process_repeated_unit_use(db: Session, user_id: int, unit_id: int) -> Tuple[List[Recommendation], List[Notification]]
```

process_repeated_unit_use(db, ...) processes repeated use of a unit for personalization and notification handling.

### `process_evaluate_lifecycle` — function · line 436

```
def process_evaluate_lifecycle(db: Session, user_id: int) -> Tuple[List[Recommendation], List[Notification]]
```

process_evaluate_lifecycle(db, ...) evaluates user lifecycle activity for personalization and notification handling.

### `get_user_notifications` — function · line 491

```
def get_user_notifications(db: Session, user_id: int, limit: int=20) -> Tuple[List[Notification], int]
```

get_user_notifications(db, user_id, ...) returns notification records for the specified user.

### `get_home_content` — function · line 516

```
def get_home_content(db: Session, user_id: int) -> dict
```

get_home_content(db, user_id) assembles and returns the user's home-screen content, including personalized recommendations and health content.

# Dependencies

Project files this file uses:

- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)

Libraries: `logging`, `datetime`, `typing`, `os`, `sys`, `sqlalchemy`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
