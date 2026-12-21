---
type: Source File
title: backend/app/schemas/personalization.py
description: Defines Pydantic request and response schemas for personalization consent, preferences, home content, events, and notifications.
resource: backend/app/schemas/personalization.py
tags:
- python
- request-response-schemas
role: Request/response schemas
language: python
lines: 225
symbols: 22
source_sha256: d016ea4625db050f2953e7893d15473ca9d17b1c21d37b773b2958e36ce5ce15
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Defines Pydantic request and response schemas for personalization consent, preferences, home content, events, and notifications.

# Functions and classes

### `_agentic_lenient_value` — function · line 12

```
def _agentic_lenient_value(cls, name, value)
```

Takes a model class, field name, and value, and converts certain database values to the declared field type, including numbers or dates to strings, numeric values to integers, datetimes to dates, and JSON strings to lists or dictionaries; otherwise it returns the value unchanged.

### `ConsentRequest` — class · line 59

```
class ConsentRequest(BaseModel)
```

Validates a consent-update request containing `personalization_allowed` and `notification_targeting_allowed` boolean values.

### `ConsentResponse` — class · line 66

```
class ConsentResponse(BaseModel)
```

Defines a consent-status response with optional personalization and notification-targeting booleans and an optional update timestamp.

#### `ConsentResponse._agentic_lenient` — method · line 76

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `ConsentResponse` field.

### `PreferencesRequest` — class · line 80

```
class PreferencesRequest(BaseModel)
```

Validates a preferences-update request with an optional preferred unit ID and an online-consultation preference boolean.

### `PreferencesResponse` — class · line 87

```
class PreferencesResponse(BaseModel)
```

Defines a preferences response with an optional preferred unit ID and optional online-consultation preference.

#### `PreferencesResponse._agentic_lenient` — method · line 96

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `PreferencesResponse` field.

### `RecommendationItem` — class · line 100

```
class RecommendationItem(BaseModel)
```

Defines a home recommendation item with optional identifiers, entity type, title, reason, and sample-data flag.

#### `RecommendationItem._agentic_lenient` — method · line 113

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `RecommendationItem` field.

### `HealthTipItem` — class · line 117

```
class HealthTipItem(BaseModel)
```

Defines a home health-tip item with optional ID, title, body, topic, and sample-data flag.

#### `HealthTipItem._agentic_lenient` — method · line 129

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `HealthTipItem` field.

### `SearchItemBrief` — class · line 133

```
class SearchItemBrief(BaseModel)
```

Defines a brief search item with optional ID, name, category, description, location, unit, designation, and sample-data flag.

#### `SearchItemBrief._agentic_lenient` — method · line 147

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `SearchItemBrief` field.

### `HomeResponse` — class · line 151

```
class HomeResponse(BaseModel)
```

Defines home-page response data for personalization status, persona, recommendations, blogs, videos, health tips, and sample-data status.

#### `HomeResponse._agentic_lenient` — method · line 164

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `HomeResponse` field.

### `PersonalizationEventRequest` — class · line 168

```
class PersonalizationEventRequest(BaseModel)
```

Validates a request to submit a personalization event.

### `NotificationItem` — class · line 184

```
class NotificationItem(BaseModel)
```

Defines an item in a personalization notifications response.

#### `NotificationItem._agentic_lenient` — method · line 197

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `NotificationItem` field.

### `PersonalizationEventResponse` — class · line 201

```
class PersonalizationEventResponse(BaseModel)
```

Defines the response schema for a submitted personalization event.

#### `PersonalizationEventResponse._agentic_lenient` — method · line 211

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `PersonalizationEventResponse` field.

### `NotificationsResponse` — class · line 215

```
class NotificationsResponse(BaseModel)
```

Defines the response schema for a collection of personalization notifications.

#### `NotificationsResponse._agentic_lenient` — method · line 223

```
def _agentic_lenient(cls, value, info)
```

Takes a field value and Pydantic validation info and returns the value normalized by `_agentic_lenient_value` for the corresponding `NotificationsResponse` field.

# Dependencies

Libraries: `pydantic`, `datetime`, `typing`

# Related

- [Architecture overview](/architecture.md)
