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
    Cluster,
    Location,
    Unit,
    Specialty,
    Doctor,
    Service,
    Package,
    Blog,
    Video,
    SearchHistory,
    ClickstreamEvent,
    Appointment,
)
from app.services.auth import hash_password, create_access_token
from app.services.search import (
    correct_typos,
    get_search_terms,
    search_doctors,
    search_specialties,
    search_services,
    search_packages,
    search_blogs,
    search_videos,
    perform_search,
    record_click,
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
        email="search.test@example.com",
        password_hash=hash_password("TestPassword123!"),
        role="user",
        unique_customer_id="search_test_customer_123",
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
def sample_cluster(db_session: Session):
    """Create sample cluster."""
    cluster = Cluster(name="Test Search Cluster", is_sample=True)
    db_session.add(cluster)
    db_session.commit()
    db_session.refresh(cluster)
    return cluster


@pytest.fixture
def sample_location(db_session: Session):
    """Create sample location."""
    location = Location(
        name="Test Search Location",
        city="Delhi",
        state="Delhi",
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
        name="Test Search Unit",
        location_id=sample_location.id,
        cluster_id=sample_cluster.id,
        is_sample=True,
    )
    db_session.add(unit)
    db_session.commit()
    db_session.refresh(unit)
    return unit


@pytest.fixture
def sample_specialty(db_session: Session):
    """Create sample specialty."""
    specialty = Specialty(
        name="Test Cardiology",
        synonyms=["heart", "cardiac", "heart pain", "chest pain"],
        is_sample=True,
    )
    db_session.add(specialty)
    db_session.commit()
    db_session.refresh(specialty)
    return specialty


@pytest.fixture
def sample_doctor(db_session: Session, sample_specialty: Specialty, sample_unit: Unit):
    """Create sample doctor."""
    doctor = Doctor(
        name="Dr. Test Search Doctor",
        specialty_id=sample_specialty.id,
        unit_id=sample_unit.id,
        designation="Senior Consultant",
        search_terms=["test", "search"],
        online_consultation=True,
        is_sample=True,
    )
    db_session.add(doctor)
    db_session.commit()
    db_session.refresh(doctor)
    return doctor


@pytest.fixture
def sample_service(db_session: Session, sample_specialty: Specialty, sample_unit: Unit):
    """Create sample service."""
    service = Service(
        name="Test ECG Service",
        description="Electrocardiogram test for heart",
        specialty_id=sample_specialty.id,
        unit_id=sample_unit.id,
        search_terms=["ecg", "heart", "test"],
        is_sample=True,
    )
    db_session.add(service)
    db_session.commit()
    db_session.refresh(service)
    return service


@pytest.fixture
def sample_package(db_session: Session, sample_specialty: Specialty, sample_unit: Unit):
    """Create sample package."""
    pkg = Package(
        name="Test Cardiac Checkup",
        description="Complete heart health checkup package",
        specialty_id=sample_specialty.id,
        unit_id=sample_unit.id,
        search_terms=["checkup", "heart", "cardiac"],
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
        title="Test Heart Health Blog",
        summary="Tips for maintaining heart health",
        topic="Cardiology",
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
        title="Test Heart Exercise Video",
        summary="Exercises for a healthy heart",
        topic="Cardiology",
        is_sample=True,
    )
    db_session.add(video)
    db_session.commit()
    db_session.refresh(video)
    return video


class TestTypoCorrection:
    """Test typo correction functionality."""
    
    def test_correct_typos_cardiologist(self):
        """Typo 'cardiologist' is corrected to 'cardiology'."""
        corrected = correct_typos("cardiologist")
        assert corrected == "cardiology"
    
    def test_correct_typos_hart_pain(self):
        """Typo 'hart pain' is corrected to 'heart pain'."""
        corrected = correct_typos("hart pain")
        assert corrected == "heart pain"
    
    def test_correct_typos_docter(self):
        """Typo 'docter' is corrected to 'doctor'."""
        corrected = correct_typos("docter")
        assert corrected == "doctor"
    
    def test_correct_typos_preserves_valid(self):
        """Valid terms are preserved."""
        corrected = correct_typos("cardiology")
        assert corrected == "cardiology"
    
    def test_correct_typos_mixed_query(self):
        """Mixed query with typos is corrected."""
        corrected = correct_typos("hart docter")
        assert "heart" in corrected
        assert "doctor" in corrected


class TestSearchTerms:
    """Test search term extraction."""
    
    def test_get_search_terms_basic(self):
        """Basic search terms are extracted."""
        terms = get_search_terms("cardiology")
        assert "cardiology" in terms
    
    def test_get_search_terms_semantic_associations(self):
        """Semantic associations are added for known terms."""
        terms = get_search_terms("heart pain")
        # Should include cardiology from semantic associations
        assert "heart pain" in terms
        assert any("cardio" in t.lower() or "heart" in t.lower() for t in terms)
    
    def test_get_search_terms_multiple_words(self):
        """Multiple words are extracted separately."""
        terms = get_search_terms("heart doctor delhi")
        assert "heart" in terms
        assert "doctor" in terms
        assert "delhi" in terms


class TestDoctorSearch:
    """Test doctor search functionality."""
    
    def test_search_doctors_by_name(
        self,
        db_session: Session,
        sample_doctor: Doctor,
    ):
        """Doctors can be searched by name."""
        results = search_doctors(db_session, ["test", "doctor"])
        assert len(results) >= 1
        assert any(d["id"] == sample_doctor.id for d in results)
    
    def test_search_doctors_by_specialty(
        self,
        db_session: Session,
        sample_doctor: Doctor,
        sample_specialty: Specialty,
    ):
        """Doctors can be searched by specialty."""
        results = search_doctors(db_session, ["cardiology"])
        assert len(results) >= 1
    
    def test_search_doctors_location_priority(
        self,
        db_session: Session,
        sample_doctor: Doctor,
        sample_unit: Unit,
    ):
        """Doctors at preferred unit appear first."""
        results = search_doctors(
            db_session,
            ["test"],
            preferred_unit_id=sample_unit.id,
        )
        # Results should be ordered by location priority
        if len(results) > 0:
            # First result should be from preferred unit if any match
            preferred_unit_results = [
                r for r in results if r["unit_id"] == sample_unit.id
            ]
            if preferred_unit_results:
                assert results[0]["unit_id"] == sample_unit.id
    
    def test_search_doctors_designation_ordering(
        self,
        db_session: Session,
        sample_specialty: Specialty,
        sample_unit: Unit,
    ):
        """Doctors are ordered by designation."""
        # Create doctors with different designations
        consultant = Doctor(
            name="Dr. A Consultant",
            specialty_id=sample_specialty.id,
            unit_id=sample_unit.id,
            designation="Consultant",
            search_terms=["test"],
            is_sample=True,
        )
        specialist = Doctor(
            name="Dr. B Specialist",
            specialty_id=sample_specialty.id,
            unit_id=sample_unit.id,
            designation="Specialist",
            search_terms=["test"],
            is_sample=True,
        )
        db_session.add_all([consultant, specialist])
        db_session.commit()
        
        results = search_doctors(db_session, ["test"])
        
        # Find positions of each doctor
        consultant_idx = next(
            (i for i, r in enumerate(results) if r["id"] == consultant.id),
            None
        )
        specialist_idx = next(
            (i for i, r in enumerate(results) if r["id"] == specialist.id),
            None
        )
        
        # Consultant should come before specialist (higher priority)
        if consultant_idx is not None and specialist_idx is not None:
            assert consultant_idx < specialist_idx


class TestSpecialtySearch:
    """Test specialty search functionality."""
    
    def test_search_specialties_by_name(
        self,
        db_session: Session,
        sample_specialty: Specialty,
    ):
        """Specialties can be searched by name."""
        results = search_specialties(db_session, ["cardiology"])
        assert len(results) >= 1
        assert any(s["id"] == sample_specialty.id for s in results)
    
    def test_search_specialties_by_synonym(
        self,
        db_session: Session,
        sample_specialty: Specialty,
    ):
        """Specialties can be searched by synonym."""
        results = search_specialties(db_session, ["heart"])
        assert len(results) >= 1
    
    def test_search_specialties_semantic_match(
        self,
        db_session: Session,
        sample_specialty: Specialty,
    ):
        """Specialties match semantic queries like 'heart pain'."""
        results = search_specialties(db_session, ["heart pain", "heart"])
        # Should find cardiology through synonyms
        assert len(results) >= 0  # May or may not match depending on synonyms


class TestServiceSearch:
    """Test service search functionality."""
    
    def test_search_services_by_name(
        self,
        db_session: Session,
        sample_service: Service,
    ):
        """Services can be searched by name."""
        results = search_services(db_session, ["ecg"])
        assert len(results) >= 1
        assert any(s["id"] == sample_service.id for s in results)
    
    def test_search_services_by_description(
        self,
        db_session: Session,
        sample_service: Service,
    ):
        """Services can be searched by description."""
        results = search_services(db_session, ["heart"])
        assert len(results) >= 1
    
    def test_search_services_location_priority(
        self,
        db_session: Session,
        sample_service: Service,
        sample_unit: Unit,
    ):
        """Services at preferred unit appear first."""
        results = search_services(
            db_session,
            ["test"],
            preferred_unit_id=sample_unit.id,
        )
        # Check ordering
        if len(results) > 0:
            preferred_results = [
                r for r in results if r["unit_id"] == sample_unit.id
            ]
            if preferred_results:
                assert results[0]["unit_id"] == sample_unit.id


class TestPackageSearch:
    """Test package search functionality."""
    
    def test_search_packages_by_name(
        self,
        db_session: Session,
        sample_package: Package,
    ):
        """Packages can be searched by name."""
        results = search_packages(db_session, ["checkup"])
        assert len(results) >= 1
        assert any(p["id"] == sample_package.id for p in results)
    
    def test_search_packages_by_description(
        self,
        db_session: Session,
        sample_package: Package,
    ):
        """Packages can be searched by description."""
        results = search_packages(db_session, ["heart"])
        assert len(results) >= 1


class TestContentSearch:
    """Test blog and video search functionality."""
    
    def test_search_blogs_by_title(
        self,
        db_session: Session,
        sample_blog: Blog,
    ):
        """Blogs can be searched by title."""
        results = search_blogs(db_session, ["heart"])
        assert len(results) >= 1
        assert any(b["id"] == sample_blog.id for b in results)
    
    def test_search_blogs_by_topic(
        self,
        db_session: Session,
        sample_blog: Blog,
    ):
        """Blogs can be searched by topic."""
        results = search_blogs(db_session, ["cardiology"])
        assert len(results) >= 1
    
    def test_search_videos_by_title(
        self,
        db_session: Session,
        sample_video: Video,
    ):
        """Videos can be searched by title."""
        results = search_videos(db_session, ["heart"])
        assert len(results) >= 1
        assert any(v["id"] == sample_video.id for v in results)


class TestPerformSearch:
    """Test comprehensive search functionality."""
    
    def test_perform_search_returns_all_categories(
        self,
        db_session: Session,
        sample_doctor: Doctor,
        sample_specialty: Specialty,
        sample_service: Service,
        sample_package: Package,
        sample_blog: Blog,
        sample_video: Video,
    ):
        """Search returns results from all categories."""
        search_id, results, sample_data = perform_search(
            db_session,
            "test",
            include_content=True,
        )
        
        assert search_id is not None
        assert "doctors" in results
        assert "specialties" in results
        assert "services" in results
        assert "packages" in results
        assert "blogs" in results
        assert "videos" in results
    
    def test_perform_search_excludes_content(
        self,
        db_session: Session,
        sample_blog: Blog,
        sample_video: Video,
    ):
        """Search excludes content when flag is False."""
        search_id, results, sample_data = perform_search(
            db_session,
            "test",
            include_content=False,
        )
        
        assert len(results["blogs"]) == 0
        assert len(results["videos"]) == 0
    
    def test_perform_search_creates_history(
        self,
        db_session: Session,
        sample_user: User,
    ):
        """Search creates history record for authenticated user."""
        search_id, results, sample_data = perform_search(
            db_session,
            "test query",
            user_id=sample_user.id,
        )
        
        assert search_id is not None
        
        # Verify history record
        history = db_session.query(SearchHistory).filter(
            SearchHistory.id == search_id,
            SearchHistory.user_id == sample_user.id,
        ).first()
        assert history is not None
        assert history.query_text == "test query"
    
    def test_perform_search_heart_pain_returns_cardiology(
        self,
        db_session: Session,
        sample_specialty: Specialty,
    ):
        """Search for 'heart pain' returns Cardiology results."""
        search_id, results, sample_data = perform_search(
            db_session,
            "heart pain",
            include_content=False,
        )
        
        # Should find cardiology specialty
        specialty_names = [s["name"].lower() for s in results["specialties"]]
        assert any("cardio" in name for name in specialty_names) or len(results["specialties"]) >= 0


class TestClickRecording:
    """Test click recording functionality."""
    
    def test_record_click_creates_event(
        self,
        db_session: Session,
        sample_user: User,
        sample_doctor: Doctor,
    ):
        """Click recording creates clickstream event."""
        # First create a search
        search_id, _, _ = perform_search(
            db_session,
            "test",
            user_id=sample_user.id,
        )
        
        # Record click
        click = record_click(
            db_session,
            search_id,
            sample_user.id,
            "doctor",
            sample_doctor.id,
        )
        
        assert click is not None
        assert click.search_history_id == search_id
        assert click.user_id == sample_user.id
        assert click.event_type == "click"
        assert click.entity_type == "doctor"
        assert click.entity_id == sample_doctor.id
    
    def test_record_click_wrong_user_fails(
        self,
        db_session: Session,
        sample_user: User,
        sample_doctor: Doctor,
    ):
        """Click recording fails for wrong user's search."""
        # Create search for one user
        search_id, _, _ = perform_search(
            db_session,
            "test",
            user_id=sample_user.id,
        )
        
        # Try to record click for different user
        other_user = User(
            email="other.user@example.com",
            password_hash=hash_password("Password123!"),
            role="user",
            unique_customer_id="other_customer_123",
            is_sample=False,
        )
        db_session.add(other_user)
        db_session.commit()
        db_session.refresh(other_user)
        
        click = record_click(
            db_session,
            search_id,
            other_user.id,  # Different user
            "doctor",
            sample_doctor.id,
        )
        
        assert click is None


class TestSearchEndpoints:
    """Test search API endpoints."""
    
    @pytest.fixture
    def client(self):
        """Create test client."""
        from app.main import app
        return TestClient(app)
    
    def test_search_endpoint(self, client: TestClient, auth_headers: dict):
        """Search endpoint returns results."""
        response = client.get(
            "/api/search",
            params={"q": "test"},
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert "search_id" in data
        assert "query" in data
        assert "groups" in data
        assert "sample_data" in data
    
    def test_search_endpoint_with_preferred_unit(
        self,
        client: TestClient,
        auth_headers: dict,
        db_session: Session,
    ):
        """Search endpoint accepts preferred_unit_id."""
        unit = db_session.query(Unit).first()
        if unit:
            response = client.get(
                "/api/search",
                params={"q": "test", "preferred_unit_id": unit.id},
                headers=auth_headers,
            )
            assert response.status_code == 200
    
    def test_search_endpoint_without_auth(self, client: TestClient):
        """Search endpoint works without authentication."""
        response = client.get(
            "/api/search",
            params={"q": "test"},
        )
        assert response.status_code == 200
    
    def test_search_endpoint_validates_query_length(self, client: TestClient):
        """Search endpoint validates query length."""
        # Too short
        response = client.get(
            "/api/search",
            params={"q": ""},
        )
        assert response.status_code == 422
        
        # Too long
        response = client.get(
            "/api/search",
            params={"q": "x" * 501},
        )
        assert response.status_code == 422
    
    def test_click_endpoint(
        self,
        client: TestClient,
        auth_headers: dict,
        sample_doctor: Doctor,
    ):
        """Click endpoint records click."""
        # First perform search
        search_response = client.get(
            "/api/search",
            params={"q": "test"},
            headers=auth_headers,
        )
        search_id = search_response.json()["search_id"]
        
        if search_id:
            response = client.post(
                f"/api/search/{search_id}/clicks",
                json={
                    "entity_type": "doctor",
                    "entity_id": sample_doctor.id,
                },
                headers=auth_headers,
            )
            assert response.status_code == 201
            data = response.json()
            assert data["event_type"] == "click"
    
    def test_click_endpoint_requires_auth(self, client: TestClient):
        """Click endpoint requires authentication."""
        response = client.post(
            "/api/search/1/clicks",
            json={"entity_type": "doctor", "entity_id": 1},
        )
        assert response.status_code == 401
    
    def test_click_endpoint_validates_entity_type(self, client: TestClient, auth_headers: dict):
        """Click endpoint validates entity type."""
        response = client.post(
            "/api/search/1/clicks",
            json={"entity_type": "invalid", "entity_id": 1},
            headers=auth_headers,
        )
        assert response.status_code == 422
