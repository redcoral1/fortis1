---
type: Source File
title: backend/app/models/domain.py
description: Defines SQLAlchemy database models for Fortis accounts, catalog content, user activity, personalization, and notifications.
resource: backend/app/models/domain.py
tags:
- python
- database-models
role: Database models
language: python
lines: 434
symbols: 26
source_sha256: 4039fb91fe6e40429a80a139718c58ceda266291a83189f13d18c4dcbbd3ef5d
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Defines SQLAlchemy database models for Fortis accounts, catalog content, user activity, personalization, and notifications.

# Functions and classes

### `User` — class · line 39

```
class User(Base)
```

Maps a Fortis user account with email, password hash, role, customer ID, activity timestamps, and relationships to that user’s tokens and application records.

### `RefreshToken` — class · line 73

```
class RefreshToken(Base)
```

Maps a user’s hashed refresh token with its expiration, revocation, and creation timestamps for token rotation and logout.

### `PasswordResetToken` — class · line 87

```
class PasswordResetToken(Base)
```

Maps a user’s hashed, expiring password-reset token, including whether and when it was used.

### `Cluster` — class · line 101

```
class Cluster(Base)
```

Maps a named Fortis location cluster and its sample-data flag, with a relationship to its units.

### `Location` — class · line 112

```
class Location(Base)
```

Maps a geographic location record used by the catalog.

### `Unit` — class · line 128

```
class Unit(Base)
```

Maps a Fortis care unit record associated with a cluster.

### `Specialty` — class · line 143

```
class Specialty(Base)
```

Maps a medical specialty record in the care catalog.

### `Doctor` — class · line 157

```
class Doctor(Base)
```

Maps a doctor record in the care catalog.

### `Service` — class · line 174

```
class Service(Base)
```

Maps a healthcare service record in the care catalog.

### `Package` — class · line 189

```
class Package(Base)
```

Maps a healthcare package record in the care catalog.

### `Blog` — class · line 204

```
class Blog(Base)
```

Maps a blog-content record.

### `Video` — class · line 215

```
class Video(Base)
```

Maps a video-content record.

### `HealthTip` — class · line 226

```
class HealthTip(Base)
```

Maps a health-tip content record.

### `Demographic` — class · line 237

```
class Demographic(Base)
```

Maps demographic information associated with a user.

### `Consent` — class · line 250

```
class Consent(Base)
```

Maps consent information associated with a user.

### `Preference` — class · line 263

```
class Preference(Base)
```

Maps preference information associated with a user.

### `Appointment` — class · line 276

```
class Appointment(Base)
```

Maps an appointment record associated with a user.

### `Booking` — class · line 294

```
class Booking(Base)
```

Maps a booking record associated with a user.

### `SearchHistory` — class · line 312

```
class SearchHistory(Base)
```

Maps a user’s catalog search history.

### `ClickstreamEvent` — class · line 327

```
class ClickstreamEvent(Base)
```

Maps a clickstream event associated with a user.

### `HealthRecord` — class · line 344

```
class HealthRecord(Base)
```

Maps a health record associated with a user.

### `EngagementEvent` — class · line 359

```
class EngagementEvent(Base)
```

Maps a user engagement event.

### `Persona` — class · line 372

```
class Persona(Base)
```

Maps a personalization persona associated with a user.

### `Recommendation` — class · line 392

```
class Recommendation(Base)
```

Maps a recommendation associated with a user.

### `AudienceCohort` — class · line 407

```
class AudienceCohort(Base)
```

Maps an audience cohort used for grouping users.

### `Notification` — class · line 419

```
class Notification(Base)
```

Maps a notification associated with a user.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)

Libraries: `os`, `sys`, `sqlalchemy`, `datetime`, `typing`, `sqlalchemy.dialects.postgresql`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
