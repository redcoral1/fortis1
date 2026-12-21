---
type: Source File
title: backend/tests/test_search.py
description: Tests search-service behavior for typo correction, query terms, catalog searches, and related search fixtures.
resource: backend/tests/test_search.py
tags:
- python
- tests
role: Tests
language: python
lines: 756
symbols: 59
source_sha256: 45a1fcd276708b7dab596da42f3c41a35fa24a869c9b68dff5cc135ae353f786
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Tests search-service behavior for typo correction, query terms, catalog searches, and related search fixtures.

# Functions and classes

### `db_session` — function · line 54

```
def db_session()
```

Provides a SQLAlchemy session from SessionLocal for a test and closes it after the test.

### `sample_user` — function · line 64

```
def sample_user(db_session: Session)
```

Creates and returns a persisted user with the search-test email, password hash, role, and customer ID.

### `auth_headers` — function · line 80

```
def auth_headers(sample_user: User)
```

Creates and returns a Bearer authorization header for sample_user.

### `sample_cluster` — function · line 87

```
def sample_cluster(db_session: Session)
```

Creates and returns a persisted sample cluster named Test Search Cluster.

### `sample_location` — function · line 97

```
def sample_location(db_session: Session)
```

Creates and returns a persisted sample location in Delhi, India.

### `sample_unit` — function · line 113

```
def sample_unit(db_session: Session, sample_cluster: Cluster, sample_location: Location)
```

Creates and returns a persisted sample unit linked to sample_cluster and sample_location.

### `sample_specialty` — function · line 128

```
def sample_specialty(db_session: Session)
```

Creates and returns a persisted sample specialty with heart-related synonyms.

### `sample_doctor` — function · line 142

```
def sample_doctor(db_session: Session, sample_specialty: Specialty, sample_unit: Unit)
```

Creates and returns a persisted sample doctor linked to sample_specialty and sample_unit, with designation and search terms.

### `sample_service` — function · line 160

```
def sample_service(db_session: Session, sample_specialty: Specialty, sample_unit: Unit)
```

Creates and returns a persisted sample ECG service linked to sample_specialty and sample_unit, with description and search terms.

### `sample_package` — function · line 177

```
def sample_package(db_session: Session, sample_specialty: Specialty, sample_unit: Unit)
```

Creates and returns a persisted sample cardiac checkup package linked to sample_specialty and sample_unit, with description and search terms.

### `sample_blog` — function · line 194

```
def sample_blog(db_session: Session)
```

Creates and returns a persisted sample heart-health blog with a summary and topic.

### `sample_video` — function · line 209

```
def sample_video(db_session: Session)
```

Creates and returns a persisted sample heart-exercise video with a summary and topic.

### `TestTypoCorrection` — class · line 223

```
class TestTypoCorrection
```

Groups tests of the correct_typos search-service function.

#### `TestTypoCorrection.test_correct_typos_cardiologist` — method · line 226

```
def test_correct_typos_cardiologist(self)
```

Checks that correct_typos corrects a misspelling of “cardiologist.”

#### `TestTypoCorrection.test_correct_typos_hart_pain` — method · line 231

```
def test_correct_typos_hart_pain(self)
```

Checks that correct_typos corrects “hart pain.”

#### `TestTypoCorrection.test_correct_typos_docter` — method · line 236

```
def test_correct_typos_docter(self)
```

Checks that correct_typos corrects “docter.”

#### `TestTypoCorrection.test_correct_typos_preserves_valid` — method · line 241

```
def test_correct_typos_preserves_valid(self)
```

Checks that correct_typos leaves a valid query unchanged.

#### `TestTypoCorrection.test_correct_typos_mixed_query` — method · line 246

```
def test_correct_typos_mixed_query(self)
```

Checks typo correction for a query containing both misspelled and valid terms.

### `TestSearchTerms` — class · line 253

```
class TestSearchTerms
```

Groups tests of query-term extraction and semantic associations.

#### `TestSearchTerms.test_get_search_terms_basic` — method · line 256

```
def test_get_search_terms_basic(self)
```

Checks that get_search_terms extracts terms from a basic query.

#### `TestSearchTerms.test_get_search_terms_semantic_associations` — method · line 261

```
def test_get_search_terms_semantic_associations(self)
```

Checks that get_search_terms includes associated terms for a query.

#### `TestSearchTerms.test_get_search_terms_multiple_words` — method · line 268

```
def test_get_search_terms_multiple_words(self)
```

Checks that get_search_terms handles a query containing multiple words.

### `TestDoctorSearch` — class · line 276

```
class TestDoctorSearch
```

Groups tests of doctor search matching and result ordering.

#### `TestDoctorSearch.test_search_doctors_by_name` — method · line 279

```
def test_search_doctors_by_name(self, db_session: Session, sample_doctor: Doctor)
```

Checks that search_doctors finds doctors by name.

#### `TestDoctorSearch.test_search_doctors_by_specialty` — method · line 289

```
def test_search_doctors_by_specialty(self, db_session: Session, sample_doctor: Doctor, sample_specialty: Specialty)
```

Checks that search_doctors finds doctors by specialty.

#### `TestDoctorSearch.test_search_doctors_location_priority` — method · line 299

```
def test_search_doctors_location_priority(self, db_session: Session, sample_doctor: Doctor, sample_unit: Unit)
```

Checks that search_doctors prioritizes location matches.

#### `TestDoctorSearch.test_search_doctors_designation_ordering` — method · line 320

```
def test_search_doctors_designation_ordering(self, db_session: Session, sample_specialty: Specialty, sample_unit: Unit)
```

Checks that search_doctors orders results using doctor designation.

### `TestSpecialtySearch` — class · line 364

```
class TestSpecialtySearch
```

Groups tests of specialty search matching.

#### `TestSpecialtySearch.test_search_specialties_by_name` — method · line 367

```
def test_search_specialties_by_name(self, db_session: Session, sample_specialty: Specialty)
```

Checks that search_specialties finds specialties by name.

#### `TestSpecialtySearch.test_search_specialties_by_synonym` — method · line 377

```
def test_search_specialties_by_synonym(self, db_session: Session, sample_specialty: Specialty)
```

Checks that search_specialties finds specialties through synonyms.

#### `TestSpecialtySearch.test_search_specialties_semantic_match` — method · line 386

```
def test_search_specialties_semantic_match(self, db_session: Session, sample_specialty: Specialty)
```

Checks that search_specialties finds specialties through semantic matching.

### `TestServiceSearch` — class · line 397

```
class TestServiceSearch
```

Groups tests of service search matching and location ordering.

#### `TestServiceSearch.test_search_services_by_name` — method · line 400

```
def test_search_services_by_name(self, db_session: Session, sample_service: Service)
```

Checks that search_services finds services by name.

#### `TestServiceSearch.test_search_services_by_description` — method · line 410

```
def test_search_services_by_description(self, db_session: Session, sample_service: Service)
```

Checks that search_services finds services by description.

#### `TestServiceSearch.test_search_services_location_priority` — method · line 419

```
def test_search_services_location_priority(self, db_session: Session, sample_service: Service, sample_unit: Unit)
```

Checks that search_services prioritizes location matches.

### `TestPackageSearch` — class · line 440

```
class TestPackageSearch
```

Groups tests of package search matching.

#### `TestPackageSearch.test_search_packages_by_name` — method · line 443

```
def test_search_packages_by_name(self, db_session: Session, sample_package: Package)
```

Checks that search_packages finds packages by name.

#### `TestPackageSearch.test_search_packages_by_description` — method · line 453

```
def test_search_packages_by_description(self, db_session: Session, sample_package: Package)
```

Checks that search_packages finds packages by description.

### `TestContentSearch` — class · line 463

```
class TestContentSearch
```

Groups tests of search across content records.

#### `TestContentSearch.test_search_blogs_by_title` — method · line 466

```
def test_search_blogs_by_title(self, db_session: Session, sample_blog: Blog)
```

Checks that search_blogs finds blog records by title.

#### `TestContentSearch.test_search_blogs_by_topic` — method · line 476

```
def test_search_blogs_by_topic(self, db_session: Session, sample_blog: Blog)
```

Blogs can be searched by topic.

#### `TestContentSearch.test_search_videos_by_title` — method · line 485

```
def test_search_videos_by_title(self, db_session: Session, sample_video: Video)
```

Videos can be searched by title.

### `TestPerformSearch` — class · line 496

```
class TestPerformSearch
```

Test comprehensive search functionality.

#### `TestPerformSearch.test_perform_search_returns_all_categories` — method · line 499

```
def test_perform_search_returns_all_categories(self, db_session: Session, sample_doctor: Doctor, sample_specialty: Specialty, sample_service: Service, sample_package: Package, sample_blog: Blog, sample_video: Video)
```

Search returns results from all categories.

#### `TestPerformSearch.test_perform_search_excludes_content` — method · line 524

```
def test_perform_search_excludes_content(self, db_session: Session, sample_blog: Blog, sample_video: Video)
```

Search excludes content when flag is False.

#### `TestPerformSearch.test_perform_search_creates_history` — method · line 540

```
def test_perform_search_creates_history(self, db_session: Session, sample_user: User)
```

Search creates history record for authenticated user.

#### `TestPerformSearch.test_perform_search_heart_pain_returns_cardiology` — method · line 562

```
def test_perform_search_heart_pain_returns_cardiology(self, db_session: Session, sample_specialty: Specialty)
```

Search for 'heart pain' returns Cardiology results.

### `TestClickRecording` — class · line 579

```
class TestClickRecording
```

Test click recording functionality.

#### `TestClickRecording.test_record_click_creates_event` — method · line 582

```
def test_record_click_creates_event(self, db_session: Session, sample_user: User, sample_doctor: Doctor)
```

Click recording creates clickstream event.

#### `TestClickRecording.test_record_click_wrong_user_fails` — method · line 612

```
def test_record_click_wrong_user_fails(self, db_session: Session, sample_user: User, sample_doctor: Doctor)
```

Click recording fails for wrong user's search.

### `TestSearchEndpoints` — class · line 649

```
class TestSearchEndpoints
```

Test search API endpoints.

#### `TestSearchEndpoints.client` — method · line 653

```
def client(self)
```

Create test client.

#### `TestSearchEndpoints.test_search_endpoint` — method · line 658

```
def test_search_endpoint(self, client: TestClient, auth_headers: dict)
```

Search endpoint returns results.

#### `TestSearchEndpoints.test_search_endpoint_with_preferred_unit` — method · line 672

```
def test_search_endpoint_with_preferred_unit(self, client: TestClient, auth_headers: dict, db_session: Session)
```

Search endpoint accepts preferred_unit_id.

#### `TestSearchEndpoints.test_search_endpoint_without_auth` — method · line 688

```
def test_search_endpoint_without_auth(self, client: TestClient)
```

Search endpoint works without authentication.

#### `TestSearchEndpoints.test_search_endpoint_validates_query_length` — method · line 696

```
def test_search_endpoint_validates_query_length(self, client: TestClient)
```

Search endpoint validates query length.

#### `TestSearchEndpoints.test_click_endpoint` — method · line 712

```
def test_click_endpoint(self, client: TestClient, auth_headers: dict, sample_doctor: Doctor)
```

Click endpoint records click.

#### `TestSearchEndpoints.test_click_endpoint_requires_auth` — method · line 740

```
def test_click_endpoint_requires_auth(self, client: TestClient)
```

Click endpoint requires authentication.

#### `TestSearchEndpoints.test_click_endpoint_validates_entity_type` — method · line 748

```
def test_click_endpoint_validates_entity_type(self, client: TestClient, auth_headers: dict)
```

Click endpoint validates entity type.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)
- [backend/app/services/search.py](/files/backend/app/services/search.py.md)

Libraries: `pytest`, `datetime`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
