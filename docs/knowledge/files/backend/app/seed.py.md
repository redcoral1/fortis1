---
type: Source File
title: backend/app/seed.py
description: 'Seed data: `generate_unique_customer_id`, `seed_clusters`, `seed_locations`, `seed_units` and 11 more.'
resource: backend/app/seed.py
tags:
- python
- seed-data
role: Seed data
language: python
lines: 564
symbols: 15
source_sha256: a27a04775231b2310c69714d25708774f21e3d0599e63211ffeeb85248006c58
generated:
  by: agentic-sdlc/knowledge-1
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Seed data: `generate_unique_customer_id`, `seed_clusters`, `seed_locations`, `seed_units` and 11 more.

# Functions and classes

### `generate_unique_customer_id` — function · line 60

```
def generate_unique_customer_id() -> str
```

Generate a unique customer identifier.

### `seed_clusters` — function · line 65

```
def seed_clusters(db: Session) -> dict
```

Seed sample Fortis location clusters.

### `seed_locations` — function · line 93

```
def seed_locations(db: Session) -> dict
```

Seed sample geographic locations.

### `seed_units` — function · line 132

```
def seed_units(db: Session, clusters: dict, locations: dict) -> dict
```

Seed sample hospital units.

### `seed_specialties` — function · line 172

```
def seed_specialties(db: Session) -> dict
```

Seed sample specialties and departments.

### `seed_doctors` — function · line 215

```
def seed_doctors(db: Session, units: dict, specialties: dict) -> dict
```

Seed sample doctor profiles.

### `seed_services` — function · line 258

```
def seed_services(db: Session, units: dict, specialties: dict) -> dict
```

Seed sample healthcare services.

### `seed_packages` — function · line 307

```
def seed_packages(db: Session, units: dict, specialties: dict) -> dict
```

Seed sample health and care packages.

### `seed_blogs` — function · line 348

```
def seed_blogs(db: Session) -> dict
```

Seed sample blog content.

### `seed_videos` — function · line 384

```
def seed_videos(db: Session) -> dict
```

Seed sample video content.

### `seed_health_tips` — function · line 418

```
def seed_health_tips(db: Session) -> dict
```

Seed sample health tips.

### `seed_audience_cohorts` — function · line 452

```
def seed_audience_cohorts(db: Session) -> dict
```

Seed sample audience cohorts for notification targeting.

### `seed_sample_users` — function · line 483

```
def seed_sample_users(db: Session, units: dict) -> dict
```

Seed sample user accounts with related data.

### `seed_mock_data` — function · line 521

```
def seed_mock_data(db: Session) -> None
```

Seed all mock data in the correct dependency order.

### `seed_data_on_startup` — function · line 548

```
def seed_data_on_startup() -> None
```

Seed data on application startup if tables are empty.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)

Libraries: `logging`, `random`, `secrets`, `datetime`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
