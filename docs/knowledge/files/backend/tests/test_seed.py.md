---
type: Source File
title: backend/tests/test_seed.py
description: Tests that mock-data seeding is repeatable and supplies valid, related sample records for application features.
resource: backend/tests/test_seed.py
tags:
- python
- tests
role: Tests
language: python
lines: 376
symbols: 37
source_sha256: cf6d365936aceb2993a42a3059e8d1cc21fc2d3b4de4b726e8995532b14a21d9
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Tests that mock-data seeding is repeatable and supplies valid, related sample records for application features.

# Functions and classes

### `setup_database` — function · line 53

```
def setup_database()
```

Creates the model tables before seed tests and leaves them in place afterward.

### `db_session` — function · line 61

```
def db_session()
```

Provides a SessionLocal database session to a test and closes it afterward.

### `TestSeedIdempotency` — class · line 70

```
class TestSeedIdempotency
```

Groups tests that the seed function runs and does not duplicate seeded records.

#### `TestSeedIdempotency.test_seed_runs_without_error` — method · line 73

```
def test_seed_runs_without_error(self, setup_database, db_session: Session)
```

Runs seed_mock_data with a database session and asserts it completes without raising an exception.

#### `TestSeedIdempotency.test_seed_is_idempotent` — method · line 78

```
def test_seed_is_idempotent(self, setup_database, db_session: Session)
```

Runs seed_mock_data twice and asserts counts for clusters, locations, units, specialties, doctors, services, packages, blogs, videos, health tips, cohorts, and users do not increase on the second run.

### `TestSeedDataPresence` — class · line 115

```
class TestSeedDataPresence
```

Groups tests that seeding populates the required application tables.

#### `TestSeedDataPresence.test_clusters_have_data` — method · line 118

```
def test_clusters_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts at least one Cluster exists.

#### `TestSeedDataPresence.test_locations_have_data` — method · line 124

```
def test_locations_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts at least one Location exists.

#### `TestSeedDataPresence.test_units_have_data` — method · line 130

```
def test_units_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts at least one Unit exists.

#### `TestSeedDataPresence.test_specialties_have_data` — method · line 136

```
def test_specialties_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts at least one Specialty exists, including Cardiology.

#### `TestSeedDataPresence.test_doctors_have_data` — method · line 148

```
def test_doctors_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts at least one Doctor exists.

#### `TestSeedDataPresence.test_services_have_data` — method · line 154

```
def test_services_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts seeded Service data is present.

#### `TestSeedDataPresence.test_packages_have_data` — method · line 160

```
def test_packages_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts seeded Package data is present.

#### `TestSeedDataPresence.test_blogs_have_data` — method · line 166

```
def test_blogs_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts seeded Blog data is present.

#### `TestSeedDataPresence.test_videos_have_data` — method · line 172

```
def test_videos_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts seeded Video data is present.

#### `TestSeedDataPresence.test_health_tips_have_data` — method · line 178

```
def test_health_tips_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts seeded HealthTip data is present.

#### `TestSeedDataPresence.test_audience_cohorts_have_data` — method · line 184

```
def test_audience_cohorts_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts seeded AudienceCohort data is present.

#### `TestSeedDataPresence.test_users_have_data` — method · line 190

```
def test_users_have_data(self, setup_database, db_session: Session)
```

Seeds the database and asserts seeded User data is present.

### `TestSeedDataQuality` — class · line 197

```
class TestSeedDataQuality
```

Groups tests of seeded field values, sample flags, and relationship references.

#### `TestSeedDataQuality.test_specialty_has_synonyms` — method · line 200

```
def test_specialty_has_synonyms(self, setup_database, db_session: Session)
```

Checks that a seeded specialty has synonym data.

#### `TestSeedDataQuality.test_doctors_have_valid_specialty` — method · line 215

```
def test_doctors_have_valid_specialty(self, setup_database, db_session: Session)
```

Checks that seeded doctors reference valid specialties.

#### `TestSeedDataQuality.test_doctors_have_valid_unit` — method · line 226

```
def test_doctors_have_valid_unit(self, setup_database, db_session: Session)
```

Checks that seeded doctors reference valid units.

#### `TestSeedDataQuality.test_units_have_valid_location` — method · line 237

```
def test_units_have_valid_location(self, setup_database, db_session: Session)
```

Checks that seeded units reference valid locations.

#### `TestSeedDataQuality.test_units_have_valid_cluster` — method · line 248

```
def test_units_have_valid_cluster(self, setup_database, db_session: Session)
```

Checks that seeded units reference valid clusters.

#### `TestSeedDataQuality.test_sample_data_flagged` — method · line 259

```
def test_sample_data_flagged(self, setup_database, db_session: Session)
```

Checks that seeded sample records are marked as sample data.

#### `TestSeedDataQuality.test_sample_users_have_valid_password` — method · line 273

```
def test_sample_users_have_valid_password(self, setup_database, db_session: Session)
```

Checks that seeded sample users have passwords that pass the test's validity assertion.

### `TestSeedDataRelationships` — class · line 287

```
class TestSeedDataRelationships
```

Groups tests of seeded doctor, unit, location, and cluster relationships.

#### `TestSeedDataRelationships.test_doctor_specialty_relationship` — method · line 290

```
def test_doctor_specialty_relationship(self, setup_database, db_session: Session)
```

Checks the relationship between seeded doctors and their specialties.

#### `TestSeedDataRelationships.test_doctor_unit_relationship` — method · line 299

```
def test_doctor_unit_relationship(self, setup_database, db_session: Session)
```

Checks the relationship between seeded doctors and their units.

#### `TestSeedDataRelationships.test_unit_location_relationship` — method · line 308

```
def test_unit_location_relationship(self, setup_database, db_session: Session)
```

Checks the relationship between seeded units and their locations.

#### `TestSeedDataRelationships.test_unit_cluster_relationship` — method · line 317

```
def test_unit_cluster_relationship(self, setup_database, db_session: Session)
```

Checks the relationship between seeded units and their clusters.

### `TestSeedDataForSearch` — class · line 327

```
class TestSeedDataForSearch
```

Groups tests that seeded records provide data cases needed by search behavior.

#### `TestSeedDataForSearch.test_cardiology_has_heart_synonym` — method · line 330

```
def test_cardiology_has_heart_synonym(self, setup_database, db_session: Session)
```

Checks that Cardiology includes a heart-related synonym for search.

#### `TestSeedDataForSearch.test_multiple_units_for_location_fallback` — method · line 343

```
def test_multiple_units_for_location_fallback(self, setup_database, db_session: Session)
```

Checks that the seed data provides multiple units for a location-fallback search case.

#### `TestSeedDataForSearch.test_multiple_clusters_for_fallback` — method · line 350

```
def test_multiple_clusters_for_fallback(self, setup_database, db_session: Session)
```

Checks that the seed data provides multiple clusters for a fallback search case.

#### `TestSeedDataForSearch.test_doctors_with_different_designations` — method · line 357

```
def test_doctors_with_different_designations(self, setup_database, db_session: Session)
```

Checks that seeded doctors have different designations for search coverage.

#### `TestSeedDataForSearch.test_content_for_phase2_search` — method · line 367

```
def test_content_for_phase2_search(self, setup_database, db_session: Session)
```

Checks that seeded content is available for Phase 2 search tests.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/seed.py](/files/backend/app/seed.py.md)

Libraries: `pytest`, `datetime`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
