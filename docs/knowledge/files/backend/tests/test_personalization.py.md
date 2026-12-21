---
type: Source File
title: backend/tests/test_personalization.py
description: Tests personalization services for consent, preferences, personas, recommendations, event processing, and notifications.
resource: backend/tests/test_personalization.py
tags:
- python
- tests
role: Tests
language: python
lines: 756
symbols: 52
source_sha256: 374dbd9d17066f33d02afda3860f794fb6848ca994b20a34638009260be1b2f8
generated:
  by: agentic-sdlc/knowledge-1+llm
  at: '2026-12-21T13:24:36Z'
status: stable
---

# Purpose

Tests personalization services for consent, preferences, personas, recommendations, event processing, and notifications.

# Functions and classes

### `db_session` — function · line 66

```
def db_session()
```

Provides a SQLAlchemy session from SessionLocal for a test and closes it after the test.

### `sample_user` — function · line 76

```
def sample_user(db_session: Session)
```

Creates and returns a persisted user with the personalization-test email, password hash, role, and customer ID.

### `auth_headers` — function · line 92

```
def auth_headers(sample_user: User)
```

Creates and returns a Bearer authorization header for sample_user.

### `sample_consent` — function · line 99

```
def sample_consent(db_session: Session, sample_user: User)
```

Creates and returns persisted consent for sample_user, allowing personalization and notification targeting.

### `sample_specialty` — function · line 113

```
def sample_specialty(db_session: Session)
```

Creates and returns a persisted sample cardiology specialty with heart-related synonyms.

### `sample_cluster` — function · line 127

```
def sample_cluster(db_session: Session)
```

Creates and returns a persisted sample cluster.

### `sample_location` — function · line 137

```
def sample_location(db_session: Session)
```

Creates and returns a persisted sample location in Test City, India.

### `sample_unit` — function · line 153

```
def sample_unit(db_session: Session, sample_cluster: Cluster, sample_location: Location)
```

Creates and returns a persisted sample unit linked to sample_cluster and sample_location.

### `sample_doctor` — function · line 168

```
def sample_doctor(db_session: Session, sample_specialty: Specialty, sample_unit: Unit)
```

Creates and returns a persisted sample doctor linked to sample_specialty and sample_unit.

### `sample_service` — function · line 185

```
def sample_service(db_session: Session, sample_specialty: Specialty)
```

Creates and returns a persisted sample service linked to sample_specialty.

### `sample_package` — function · line 201

```
def sample_package(db_session: Session, sample_specialty: Specialty)
```

Creates and returns a persisted sample package linked to sample_specialty.

### `sample_blog` — function · line 217

```
def sample_blog(db_session: Session)
```

Creates and returns a persisted sample blog with a summary and topic.

### `sample_video` — function · line 232

```
def sample_video(db_session: Session)
```

Creates and returns a persisted sample video with a summary and topic.

### `sample_health_tip` — function · line 247

```
def sample_health_tip(db_session: Session)
```

Creates and returns a sample HealthTip fixture for personalization tests.

### `TestConsentManagement` — class · line 261

```
class TestConsentManagement
```

Groups tests of retrieving user consent and gating personalization by consent.

#### `TestConsentManagement.test_get_user_consent_exists` — method · line 264

```
def test_get_user_consent_exists(self, db_session: Session, sample_consent: Consent)
```

Checks that get_user_consent returns consent when a user has a consent record.

#### `TestConsentManagement.test_get_user_consent_not_exists` — method · line 271

```
def test_get_user_consent_not_exists(self, db_session: Session, sample_user: User)
```

Checks the result of get_user_consent when a user has no consent record.

#### `TestConsentManagement.test_consent_gates_personalization` — method · line 276

```
def test_consent_gates_personalization(self, db_session: Session, sample_user: User)
```

Checks that consent controls whether personalization is available.

### `TestPreferenceManagement` — class · line 283

```
class TestPreferenceManagement
```

Groups tests of retrieving user preferences.

#### `TestPreferenceManagement.test_get_user_preference_exists` — method · line 286

```
def test_get_user_preference_exists(self, db_session: Session, sample_user: User, sample_unit: Unit)
```

Checks that get_user_preference returns an existing user preference.

#### `TestPreferenceManagement.test_get_user_preference_not_exists` — method · line 301

```
def test_get_user_preference_not_exists(self, db_session: Session, sample_user: User)
```

Checks the result of get_user_preference when a user has no preference record.

### `TestPersonaClassification` — class · line 307

```
class TestPersonaClassification
```

Groups tests of persona classification and persistence.

#### `TestPersonaClassification.test_classify_persona_no_consent` — method · line 310

```
def test_classify_persona_no_consent(self, db_session: Session, sample_user: User)
```

Checks persona classification behavior for a user without personalization consent.

#### `TestPersonaClassification.test_classify_persona_lapsed_user` — method · line 315

```
def test_classify_persona_lapsed_user(self, db_session: Session, sample_user: User, sample_consent: Consent)
```

Checks that classify_persona identifies a lapsed user.

#### `TestPersonaClassification.test_classify_persona_frequent_visitor` — method · line 329

```
def test_classify_persona_frequent_visitor(self, db_session: Session, sample_user: User, sample_consent: Consent, sample_specialty: Specialty, sample_unit: Unit)
```

Checks that classify_persona identifies a frequent visitor.

#### `TestPersonaClassification.test_classify_persona_preventive_seeker` — method · line 355

```
def test_classify_persona_preventive_seeker(self, db_session: Session, sample_user: User, sample_consent: Consent, sample_specialty: Specialty, sample_unit: Unit)
```

Checks that classify_persona identifies a preventive-care seeker.

#### `TestPersonaClassification.test_update_persona` — method · line 380

```
def test_update_persona(self, db_session: Session, sample_user: User, sample_consent: Consent)
```

Checks that update_persona updates a user's persona.

### `TestRecommendations` — class · line 393

```
class TestRecommendations
```

Groups tests of creating and retrieving personalized recommendations.

#### `TestRecommendations.test_create_recommendation` — method · line 396

```
def test_create_recommendation(self, db_session: Session, sample_user: User, sample_doctor: Doctor, sample_consent: Consent)
```

Checks that create_recommendation creates a recommendation record.

#### `TestRecommendations.test_get_recommendations_for_user` — method · line 418

```
def test_get_recommendations_for_user(self, db_session: Session, sample_user: User, sample_doctor: Doctor, sample_consent: Consent)
```

Checks that get_recommendations_for_user retrieves recommendations for a user.

#### `TestRecommendations.test_get_recommendations_without_consent` — method · line 439

```
def test_get_recommendations_without_consent(self, db_session: Session, sample_user: User)
```

Checks recommendation retrieval behavior when the user has not consented.

### `TestPersonalizationEvents` — class · line 449

```
class TestPersonalizationEvents
```

Groups tests of personalization processing for booking, report, unit-use, and lifecycle events.

#### `TestPersonalizationEvents.test_process_booking_incomplete` — method · line 452

```
def test_process_booking_incomplete(self, db_session: Session, sample_user: User, sample_service: Service, sample_consent: Consent)
```

Checks how process_booking_incomplete handles an incomplete booking.

#### `TestPersonalizationEvents.test_process_booking_cancelled` — method · line 478

```
def test_process_booking_cancelled(self, db_session: Session, sample_user: User, sample_doctor: Doctor, sample_consent: Consent)
```

Checks how process_booking_cancelled handles a cancelled booking.

#### `TestPersonalizationEvents.test_process_report_available` — method · line 504

```
def test_process_report_available(self, db_session: Session, sample_user: User, sample_consent: Consent)
```

Checks how process_report_available handles an available report.

#### `TestPersonalizationEvents.test_process_repeated_unit_use` — method · line 529

```
def test_process_repeated_unit_use(self, db_session: Session, sample_user: User, sample_unit: Unit, sample_consent: Consent)
```

Checks how process_repeated_unit_use handles repeated use of a unit.

#### `TestPersonalizationEvents.test_process_evaluate_lifecycle_lapsed` — method · line 554

```
def test_process_evaluate_lifecycle_lapsed(self, db_session: Session, sample_user: User, sample_consent: Consent)
```

Checks lifecycle evaluation for a lapsed user.

### `TestNotifications` — class · line 574

```
class TestNotifications
```

Groups tests of retrieving user notifications.

#### `TestNotifications.test_get_user_notifications` — method · line 577

```
def test_get_user_notifications(self, db_session: Session, sample_user: User)
```

Checks that get_user_notifications retrieves notifications for a user.

#### `TestNotifications.test_get_user_notifications_limit` — method · line 599

```
def test_get_user_notifications_limit(self, db_session: Session, sample_user: User)
```

Checks that get_user_notifications respects a requested result limit.

### `TestHomeContent` — class · line 623

```
class TestHomeContent
```

Test home content functionality.

#### `TestHomeContent.test_get_home_content_with_consent` — method · line 626

```
def test_get_home_content_with_consent(self, db_session: Session, sample_user: User, sample_consent: Consent, sample_blog: Blog, sample_video: Video, sample_health_tip: HealthTip)
```

Home content returns personalized content.

#### `TestHomeContent.test_get_home_content_without_consent` — method · line 646

```
def test_get_home_content_without_consent(self, db_session: Session, sample_user: User, sample_blog: Blog, sample_video: Video, sample_health_tip: HealthTip)
```

Home content returns content without personalization.

### `TestPersonalizationEndpoints` — class · line 666

```
class TestPersonalizationEndpoints
```

Test personalization API endpoints.

#### `TestPersonalizationEndpoints.client` — method · line 670

```
def client(self)
```

Create test client.

#### `TestPersonalizationEndpoints.test_get_consent_endpoint` — method · line 675

```
def test_get_consent_endpoint(self, client: TestClient, auth_headers: dict)
```

Get consent endpoint returns consent status.

#### `TestPersonalizationEndpoints.test_update_consent_endpoint` — method · line 684

```
def test_update_consent_endpoint(self, client: TestClient, auth_headers: dict)
```

Update consent endpoint updates consent.

#### `TestPersonalizationEndpoints.test_get_preferences_endpoint` — method · line 699

```
def test_get_preferences_endpoint(self, client: TestClient, auth_headers: dict)
```

Get preferences endpoint returns preferences.

#### `TestPersonalizationEndpoints.test_update_preferences_endpoint` — method · line 707

```
def test_update_preferences_endpoint(self, client: TestClient, auth_headers: dict)
```

Update preferences endpoint updates preferences.

#### `TestPersonalizationEndpoints.test_get_home_endpoint` — method · line 721

```
def test_get_home_endpoint(self, client: TestClient, auth_headers: dict)
```

Get home endpoint returns home content.

#### `TestPersonalizationEndpoints.test_get_notifications_endpoint` — method · line 733

```
def test_get_notifications_endpoint(self, client: TestClient, auth_headers: dict)
```

Get notifications endpoint returns notifications.

#### `TestPersonalizationEndpoints.test_personalization_event_endpoint` — method · line 741

```
def test_personalization_event_endpoint(self, client: TestClient, auth_headers: dict)
```

Personalization event endpoint processes events.

# Dependencies

Project files this file uses:

- [backend/app/database.py](/files/backend/app/database.py.md)
- [backend/app/models/__init__.py](/files/backend/app/models/__init__.py.md)
- [backend/app/services/auth.py](/files/backend/app/services/auth.py.md)
- [backend/app/services/personalization.py](/files/backend/app/services/personalization.py.md)

Libraries: `pytest`, `datetime`, `fastapi.testclient`, `os`, `sys`, `sqlalchemy.orm`

# Related

- [Architecture overview](/architecture.md)
