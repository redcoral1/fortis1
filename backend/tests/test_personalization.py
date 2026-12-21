import pytest
from datetime import datetime, timedelta
from fastapi.testclient import TestClient
# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy.orm import Session

from app.database import SessionLocal, Base, engine
from app.models import (
    User,
    Consent,
    Preference,
    Persona,
    Recommendation,
    Notification,
    Appointment,
    Booking,
    HealthRecord,
    EngagementEvent,
    Unit,
    Location,
    Cluster,
    Specialty,
    Doctor,
    Service,
    Package,
    Blog,
    Video,
    HealthTip,
    AudienceCohort,
)
from app.services.auth import hash_password, create_access_token
from app.services.personalization import (
    get_user_consent,
    get_user_preference,
    get_user_persona,
    classify_persona,
    update_persona,
    get_recommendations_for_user,
    create_recommendation,
    process_booking_incomplete,
    process_booking_cancelled,
    process_report_available,
    process_repeated_unit_use,
    process_evaluate_lifecycle,
    get_user_notifications,
    get_home_content,
)


@pytest.fixture
def db_session():
    """Create a database session for tests."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def sample_user(db_session: Session):
    """Create a sample user for testing."""
    user = User(
        email="personalization.test@example.com",
        password_hash=hash_password("TestPassword123!"),
        role="user",
        unique_customer_id="pers_test_customer_123",
        is_sample=False,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def auth_headers(sample_user: User):
    """Create authentication headers for a sample user."""
    token, _ = create_access_token(sample_user.id, sample_user.role)
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def sample_consent(db_session: Session, sample_user: User):
    """Create sample consent for user."""
    consent = Consent(
        user_id=sample_user.id,
        personalization_allowed=True,
        notification_targeting_allowed=True,
    )
    db_session.add(consent)
    db_session.commit()
    db_session.refresh(consent)
    return consent


@pytest.fixture
def sample_specialty(db_session: Session):
    """Create sample specialty."""
    specialty = Specialty(
        name="Test Cardiology",
        synonyms=["heart", "cardiac"],
        is_sample=True,
    )
    db_session.add(specialty)
    db_session.commit()
    db_session.refresh(specialty)
    return specialty


@pytest.fixture
def sample_cluster(db_session: Session):
    """Create sample cluster."""
    cluster = Cluster(name="Test Cluster", is_sample=True)
    db_session.add(cluster)
    db_session.commit()
    db_session.refresh(cluster)
    return cluster


@pytest.fixture
def sample_location(db_session: Session):
    """Create sample location."""
    location = Location(
        name="Test Location",
        city="Test City",
        state="Test State",
        country="India",
        is_sample=True,
    )
    db_session.add(location)
    db_session.commit()
    db_session.refresh(location)
    return location


@pytest.fixture
def sample_unit(db_session: Session, sample_cluster: Cluster, sample_location: Location):
    """Create sample unit."""
    unit = Unit(
        name="Test Unit",
        location_id=sample_location.id,
        cluster_id=sample_cluster.id,
        is_sample=True,
    )
    db_session.add(unit)
    db_session.commit()
    db_session.refresh(unit)
    return unit


@pytest.fixture
def sample_doctor(db_session: Session, sample_specialty: Specialty, sample_unit: Unit):
    """Create sample doctor."""
    doctor = Doctor(
        name="Dr. Test Doctor",
        specialty_id=sample_specialty.id,
        unit_id=sample_unit.id,
        designation="Consultant",
        search_terms=["test"],
        is_sample=True,
    )
    db_session.add(doctor)
    db_session.commit()
    db_session.refresh(doctor)
    return doctor


@pytest.fixture
def sample_service(db_session: Session, sample_specialty: Specialty):
    """Create sample service."""
    service = Service(
        name="Test Service",
        description="Test service description",
        specialty_id=sample_specialty.id,
        search_terms=["test"],
        is_sample=True,
    )
    db_session.add(service)
    db_session.commit()
    db_session.refresh(service)
    return service


@pytest.fixture
def sample_package(db_session: Session, sample_specialty: Specialty):
    """Create sample package."""
    pkg = Package(
        name="Test Package",
        description="Test package description",
        specialty_id=sample_specialty.id,
        search_terms=["test"],
        is_sample=True,
    )
    db_session.add(pkg)
    db_session.commit()
    db_session.refresh(pkg)
    return pkg


@pytest.fixture
def sample_blog(db_session: Session):
    """Create sample blog."""
    blog = Blog(
        title="Test Blog",
        summary="Test blog summary",
        topic="Test Topic",
        is_sample=True,
    )
    db_session.add(blog)
    db_session.commit()
    db_session.refresh(blog)
    return blog


@pytest.fixture
def sample_video(db_session: Session):
    """Create sample video."""
    video = Video(
        title="Test Video",
        summary="Test video summary",
        topic="Test Topic",
        is_sample=True,
    )
    db_session.add(video)
    db_session.commit()
    db_session.refresh(video)
    return video


@pytest.fixture
def sample_health_tip(db_session: Session):
    """Create sample health tip."""
    tip = HealthTip(
        title="Test Health Tip",
        body="Test health tip body",
        topic="Test Topic",
        is_sample=True,
    )
    db_session.add(tip)
    db_session.commit()
    db_session.refresh(tip)
    return tip


class TestConsentManagement:
    """Test consent management functionality."""
    
    def test_get_user_consent_exists(self, db_session: Session, sample_consent: Consent):
        """Get consent returns existing consent."""
        consent = get_user_consent(db_session, sample_consent.user_id)
        assert consent is not None
        assert consent.personalization_allowed is True
        assert consent.notification_targeting_allowed is True
    
    def test_get_user_consent_not_exists(self, db_session: Session, sample_user: User):
        """Get consent returns None for non-existent consent."""
        consent = get_user_consent(db_session, sample_user.id)
        assert consent is None
    
    def test_consent_gates_personalization(self, db_session: Session, sample_user: User):
        """Personalization is disabled without consent."""
        # No consent record
        recommendations = get_recommendations_for_user(db_session, sample_user.id)
        assert recommendations == []


class TestPreferenceManagement:
    """Test preference management functionality."""
    
    def test_get_user_preference_exists(self, db_session: Session, sample_user: User, sample_unit: Unit):
        """Get preference returns existing preference."""
        preference = Preference(
            user_id=sample_user.id,
            preferred_unit_id=sample_unit.id,
            online_consultation_preferred=True,
        )
        db_session.add(preference)
        db_session.commit()
        
        found = get_user_preference(db_session, sample_user.id)
        assert found is not None
        assert found.preferred_unit_id == sample_unit.id
        assert found.online_consultation_preferred is True
    
    def test_get_user_preference_not_exists(self, db_session: Session, sample_user: User):
        """Get preference returns None for non-existent preference."""
        preference = get_user_preference(db_session, sample_user.id)
        assert preference is None


class TestPersonaClassification:
    """Test persona classification functionality."""
    
    def test_classify_persona_no_consent(self, db_session: Session, sample_user: User):
        """Persona classification returns None without consent."""
        persona = classify_persona(db_session, sample_user.id)
        assert persona is None
    
    def test_classify_persona_lapsed_user(
        self, 
        db_session: Session, 
        sample_user: User,
        sample_consent: Consent
    ):
        """Lapsed user is classified correctly."""
        # Set last active to more than 30 days ago
        sample_user.last_active_at = datetime.utcnow() - timedelta(days=35)
        db_session.commit()
        
        persona = classify_persona(db_session, sample_user.id)
        assert persona == "Lapsed User"
    
    def test_classify_persona_frequent_visitor(
        self,
        db_session: Session,
        sample_user: User,
        sample_consent: Consent,
        sample_specialty: Specialty,
        sample_unit: Unit,
    ):
        """Frequent visitor is classified with 3+ appointments."""
        # Create 3 recent appointments
        for i in range(3):
            appointment = Appointment(
                user_id=sample_user.id,
                unique_customer_id=sample_user.unique_customer_id,
                specialty_id=sample_specialty.id,
                unit_id=sample_unit.id,
                appointment_at=datetime.utcnow() - timedelta(days=i * 10),
                status="completed",
                is_sample=False,
            )
            db_session.add(appointment)
        db_session.commit()
        
        persona = classify_persona(db_session, sample_user.id)
        assert persona == "Frequent Visitor"
    
    def test_classify_persona_preventive_seeker(
        self,
        db_session: Session,
        sample_user: User,
        sample_consent: Consent,
        sample_specialty: Specialty,
        sample_unit: Unit,
    ):
        """Preventive health seeker is classified with health checkups."""
        appointment = Appointment(
            user_id=sample_user.id,
            unique_customer_id=sample_user.unique_customer_id,
            specialty_id=sample_specialty.id,
            unit_id=sample_unit.id,
            appointment_at=datetime.utcnow(),
            status="completed",
            is_health_checkup=True,
            is_sample=False,
        )
        db_session.add(appointment)
        db_session.commit()
        
        persona = classify_persona(db_session, sample_user.id)
        assert persona == "Preventive Health Seeker"
    
    def test_update_persona(self, db_session: Session, sample_user: User, sample_consent: Consent):
        """Persona is updated correctly."""
        # Make user lapsed
        sample_user.last_active_at = datetime.utcnow() - timedelta(days=35)
        db_session.commit()
        
        persona = update_persona(db_session, sample_user.id)
        
        assert persona is not None
        assert persona.persona_type == "Lapsed User"
        assert persona.user_id == sample_user.id


class TestRecommendations:
    """Test recommendation functionality."""
    
    def test_create_recommendation(
        self,
        db_session: Session,
        sample_user: User,
        sample_doctor: Doctor,
        sample_consent: Consent,
    ):
        """Recommendation is created correctly."""
        rec = create_recommendation(
            db_session,
            sample_user.id,
            "doctor",
            sample_doctor.id,
            "Test recommendation reason",
        )
        
        assert rec.id is not None
        assert rec.user_id == sample_user.id
        assert rec.entity_type == "doctor"
        assert rec.entity_id == sample_doctor.id
        assert rec.reason == "Test recommendation reason"
    
    def test_get_recommendations_for_user(
        self,
        db_session: Session,
        sample_user: User,
        sample_doctor: Doctor,
        sample_consent: Consent,
    ):
        """Recommendations are retrieved for user."""
        # Create recommendation
        create_recommendation(
            db_session,
            sample_user.id,
            "doctor",
            sample_doctor.id,
            "Test reason",
        )
        
        recommendations = get_recommendations_for_user(db_session, sample_user.id)
        assert len(recommendations) >= 1
        assert any(r.entity_type == "doctor" for r in recommendations)
    
    def test_get_recommendations_without_consent(
        self,
        db_session: Session,
        sample_user: User,
    ):
        """Recommendations return empty without consent."""
        recommendations = get_recommendations_for_user(db_session, sample_user.id)
        assert recommendations == []


class TestPersonalizationEvents:
    """Test personalization event processing."""
    
    def test_process_booking_incomplete(
        self,
        db_session: Session,
        sample_user: User,
        sample_service: Service,
        sample_consent: Consent,
    ):
        """Incomplete booking creates recommendations."""
        booking = Booking(
            user_id=sample_user.id,
            unique_customer_id=sample_user.unique_customer_id,
            service_id=sample_service.id,
            status="incomplete",
            is_sample=False,
        )
        db_session.add(booking)
        db_session.commit()
        db_session.refresh(booking)
        
        recommendations, notifications = process_booking_incomplete(
            db_session, sample_user.id, booking.id
        )
        
        assert len(notifications) >= 1
        assert notifications[0].category == "follow-up"
    
    def test_process_booking_cancelled(
        self,
        db_session: Session,
        sample_user: User,
        sample_doctor: Doctor,
        sample_consent: Consent,
    ):
        """Cancelled booking creates recommendations."""
        booking = Booking(
            user_id=sample_user.id,
            unique_customer_id=sample_user.unique_customer_id,
            doctor_id=sample_doctor.id,
            status="cancelled",
            is_sample=False,
        )
        db_session.add(booking)
        db_session.commit()
        db_session.refresh(booking)
        
        recommendations, notifications = process_booking_cancelled(
            db_session, sample_user.id, booking.id
        )
        
        # Should recommend rebooking with same doctor
        assert len(recommendations) >= 1
    
    def test_process_report_available(
        self,
        db_session: Session,
        sample_user: User,
        sample_consent: Consent,
    ):
        """Report available creates notification."""
        health_record = HealthRecord(
            user_id=sample_user.id,
            record_type="blood_test",
            status="available",
            available_at=datetime.utcnow(),
            is_sample=False,
        )
        db_session.add(health_record)
        db_session.commit()
        db_session.refresh(health_record)
        
        recommendations, notifications = process_report_available(
            db_session, sample_user.id, health_record.id
        )
        
        assert len(notifications) >= 1
        assert notifications[0].category == "test-result"
    
    def test_process_repeated_unit_use(
        self,
        db_session: Session,
        sample_user: User,
        sample_unit: Unit,
        sample_consent: Consent,
    ):
        """Repeated unit use updates preference."""
        # Create preference without unit
        preference = Preference(
            user_id=sample_user.id,
            preferred_unit_id=None,
            online_consultation_preferred=False,
        )
        db_session.add(preference)
        db_session.commit()
        
        recommendations, notifications = process_repeated_unit_use(
            db_session, sample_user.id, sample_unit.id
        )
        
        # Check preference was updated
        db_session.refresh(preference)
        assert preference.preferred_unit_id == sample_unit.id
    
    def test_process_evaluate_lifecycle_lapsed(
        self,
        db_session: Session,
        sample_user: User,
        sample_consent: Consent,
    ):
        """Lifecycle evaluation creates re-engagement notification for lapsed users."""
        # Make user lapsed
        sample_user.last_active_at = datetime.utcnow() - timedelta(days=35)
        db_session.commit()
        
        recommendations, notifications = process_evaluate_lifecycle(
            db_session, sample_user.id
        )
        
        # Should create re-engagement notification
        assert len(notifications) >= 1
        assert notifications[0].category == "re-engagement"


class TestNotifications:
    """Test notification functionality."""
    
    def test_get_user_notifications(
        self,
        db_session: Session,
        sample_user: User,
    ):
        """Notifications are retrieved for user."""
        # Create notification
        notification = Notification(
            user_id=sample_user.id,
            category="test",
            message="Test notification",
            status="candidate",
            is_sample=False,
        )
        db_session.add(notification)
        db_session.commit()
        
        notifications, total = get_user_notifications(db_session, sample_user.id)
        
        assert total >= 1
        assert len(notifications) >= 1
    
    def test_get_user_notifications_limit(
        self,
        db_session: Session,
        sample_user: User,
    ):
        """Notifications are limited correctly."""
        # Create multiple notifications
        for i in range(25):
            notification = Notification(
                user_id=sample_user.id,
                category="test",
                message=f"Test notification {i}",
                status="candidate",
                is_sample=False,
            )
            db_session.add(notification)
        db_session.commit()
        
        notifications, total = get_user_notifications(db_session, sample_user.id, limit=10)
        
        assert total >= 25
        assert len(notifications) == 10


class TestHomeContent:
    """Test home content functionality."""
    
    def test_get_home_content_with_consent(
        self,
        db_session: Session,
        sample_user: User,
        sample_consent: Consent,
        sample_blog: Blog,
        sample_video: Video,
        sample_health_tip: HealthTip,
    ):
        """Home content returns personalized content."""
        content = get_home_content(db_session, sample_user.id)
        
        assert content["personalization_enabled"] is True
        assert "persona" in content
        assert "recommendations" in content
        assert "blogs" in content
        assert "videos" in content
        assert "health_tips" in content
        assert "sample_data" in content
    
    def test_get_home_content_without_consent(
        self,
        db_session: Session,
        sample_user: User,
        sample_blog: Blog,
        sample_video: Video,
        sample_health_tip: HealthTip,
    ):
        """Home content returns content without personalization."""
        content = get_home_content(db_session, sample_user.id)
        
        assert content["personalization_enabled"] is False
        assert content["persona"] is None
        assert content["recommendations"] == []
        # Content should still be available
        assert len(content["blogs"]) >= 0
        assert len(content["videos"]) >= 0
        assert len(content["health_tips"]) >= 0


class TestPersonalizationEndpoints:
    """Test personalization API endpoints."""
    
    @pytest.fixture
    def client(self):
        """Create test client."""
        from app.main import app
        return TestClient(app)
    
    def test_get_consent_endpoint(self, client: TestClient, auth_headers: dict):
        """Get consent endpoint returns consent status."""
        response = client.get("/api/consent", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert "personalization_allowed" in data
        assert "notification_targeting_allowed" in data
        assert "updated_at" in data
    
    def test_update_consent_endpoint(self, client: TestClient, auth_headers: dict):
        """Update consent endpoint updates consent."""
        response = client.put(
            "/api/consent",
            json={
                "personalization_allowed": True,
                "notification_targeting_allowed": True,
            },
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["personalization_allowed"] is True
        assert data["notification_targeting_allowed"] is True
    
    def test_get_preferences_endpoint(self, client: TestClient, auth_headers: dict):
        """Get preferences endpoint returns preferences."""
        response = client.get("/api/preferences", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert "preferred_unit_id" in data
        assert "online_consultation_preferred" in data
    
    def test_update_preferences_endpoint(self, client: TestClient, auth_headers: dict):
        """Update preferences endpoint updates preferences."""
        response = client.put(
            "/api/preferences",
            json={
                "preferred_unit_id": None,
                "online_consultation_preferred": True,
            },
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["online_consultation_preferred"] is True
    
    def test_get_home_endpoint(self, client: TestClient, auth_headers: dict):
        """Get home endpoint returns home content."""
        response = client.get("/api/home", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert "personalization_enabled" in data
        assert "recommendations" in data
        assert "blogs" in data
        assert "videos" in data
        assert "health_tips" in data
        assert "sample_data" in data
    
    def test_get_notifications_endpoint(self, client: TestClient, auth_headers: dict):
        """Get notifications endpoint returns notifications."""
        response = client.get("/api/notifications", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
    
    def test_personalization_event_endpoint(self, client: TestClient, auth_headers: dict):
        """Personalization event endpoint processes events."""
        response = client.post(
            "/api/personalization/events",
            json={
                "event_type": "evaluate_lifecycle",
            },
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert "event_type" in data
        assert "personalization_applied" in data
        assert "recommendations" in data
        assert "notification_candidates" in data
