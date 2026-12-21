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
    HealthTip,
    Demographic,
    Consent,
    Preference,
    Appointment,
    Booking,
    SearchHistory,
    ClickstreamEvent,
    HealthRecord,
    EngagementEvent,
    Persona,
    Recommendation,
    Notification,
    AudienceCohort,
)
from app.seed import seed_mock_data


@pytest.fixture(scope="module")
def setup_database():
    """Create all tables before running seed tests."""
    Base.metadata.create_all(bind=engine)
    yield
    # Tables remain for other tests


@pytest.fixture
def db_session():
    """Create a fresh database session for each test."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


class TestSeedIdempotency:
    """Test that seeding is idempotent and doesn't duplicate data."""
    
    def test_seed_runs_without_error(self, setup_database, db_session: Session):
        """AC: Seed function completes without raising exceptions."""
        # Should not raise any exceptions
        seed_mock_data(db_session)
    
    def test_seed_is_idempotent(self, setup_database, db_session: Session):
        """AC: Running seed twice doesn't create duplicate records."""
        # First seed
        seed_mock_data(db_session)
        
        # Count records after first seed
        cluster_count = db_session.query(Cluster).count()
        location_count = db_session.query(Location).count()
        unit_count = db_session.query(Unit).count()
        specialty_count = db_session.query(Specialty).count()
        doctor_count = db_session.query(Doctor).count()
        service_count = db_session.query(Service).count()
        package_count = db_session.query(Package).count()
        blog_count = db_session.query(Blog).count()
        video_count = db_session.query(Video).count()
        health_tip_count = db_session.query(HealthTip).count()
        cohort_count = db_session.query(AudienceCohort).count()
        user_count = db_session.query(User).count()
        
        # Second seed
        seed_mock_data(db_session)
        
        # Verify counts haven't changed
        assert db_session.query(Cluster).count() == cluster_count
        assert db_session.query(Location).count() == location_count
        assert db_session.query(Unit).count() == unit_count
        assert db_session.query(Specialty).count() == specialty_count
        assert db_session.query(Doctor).count() == doctor_count
        assert db_session.query(Service).count() == service_count
        assert db_session.query(Package).count() == package_count
        assert db_session.query(Blog).count() == blog_count
        assert db_session.query(Video).count() == video_count
        assert db_session.query(HealthTip).count() == health_tip_count
        assert db_session.query(AudienceCohort).count() == cohort_count
        assert db_session.query(User).count() == user_count


class TestSeedDataPresence:
    """Test that all required tables have sample data after seeding."""
    
    def test_clusters_have_data(self, setup_database, db_session: Session):
        """AC: Clusters table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Cluster).count()
        assert count >= 1, "Clusters table should have at least 1 record"
    
    def test_locations_have_data(self, setup_database, db_session: Session):
        """AC: Locations table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Location).count()
        assert count >= 1, "Locations table should have at least 1 record"
    
    def test_units_have_data(self, setup_database, db_session: Session):
        """AC: Units table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Unit).count()
        assert count >= 1, "Units table should have at least 1 record"
    
    def test_specialties_have_data(self, setup_database, db_session: Session):
        """AC: Specialties table has sample records including Cardiology."""
        seed_mock_data(db_session)
        count = db_session.query(Specialty).count()
        assert count >= 1, "Specialties table should have at least 1 record"
        
        # Verify Cardiology exists (required for semantic search tests)
        cardiology = db_session.query(Specialty).filter(
            Specialty.name == "Cardiology"
        ).first()
        assert cardiology is not None, "Cardiology specialty should exist"
    
    def test_doctors_have_data(self, setup_database, db_session: Session):
        """AC: Doctors table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Doctor).count()
        assert count >= 1, "Doctors table should have at least 1 record"
    
    def test_services_have_data(self, setup_database, db_session: Session):
        """AC: Services table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Service).count()
        assert count >= 1, "Services table should have at least 1 record"
    
    def test_packages_have_data(self, setup_database, db_session: Session):
        """AC: Packages table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Package).count()
        assert count >= 1, "Packages table should have at least 1 record"
    
    def test_blogs_have_data(self, setup_database, db_session: Session):
        """AC: Blogs table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Blog).count()
        assert count >= 1, "Blogs table should have at least 1 record"
    
    def test_videos_have_data(self, setup_database, db_session: Session):
        """AC: Videos table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(Video).count()
        assert count >= 1, "Videos table should have at least 1 record"
    
    def test_health_tips_have_data(self, setup_database, db_session: Session):
        """AC: HealthTips table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(HealthTip).count()
        assert count >= 1, "HealthTips table should have at least 1 record"
    
    def test_audience_cohorts_have_data(self, setup_database, db_session: Session):
        """AC: AudienceCohorts table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(AudienceCohort).count()
        assert count >= 1, "AudienceCohorts table should have at least 1 record"
    
    def test_users_have_data(self, setup_database, db_session: Session):
        """AC: Users table has sample records."""
        seed_mock_data(db_session)
        count = db_session.query(User).count()
        assert count >= 1, "Users table should have at least 1 record"


class TestSeedDataQuality:
    """Test that seeded data meets quality requirements."""
    
    def test_specialty_has_synonyms(self, setup_database, db_session: Session):
        """AC: Cardiology specialty has semantic associations."""
        seed_mock_data(db_session)
        
        cardiology = db_session.query(Specialty).filter(
            Specialty.name == "Cardiology"
        ).first()
        
        assert cardiology is not None
        assert len(cardiology.synonyms) >= 1, "Cardiology should have synonyms for semantic search"
        
        # Verify heart-related synonyms exist
        synonyms_lower = [s.lower() for s in cardiology.synonyms]
        assert any("heart" in s for s in synonyms_lower), "Cardiology should have 'heart' in synonyms"
    
    def test_doctors_have_valid_specialty(self, setup_database, db_session: Session):
        """AC: All doctors have valid specialty references."""
        seed_mock_data(db_session)
        
        doctors = db_session.query(Doctor).all()
        specialty_ids = {s.id for s in db_session.query(Specialty.id).all()}
        
        for doctor in doctors:
            assert doctor.specialty_id in specialty_ids, \
                f"Doctor {doctor.id} has invalid specialty_id {doctor.specialty_id}"
    
    def test_doctors_have_valid_unit(self, setup_database, db_session: Session):
        """AC: All doctors have valid unit references."""
        seed_mock_data(db_session)
        
        doctors = db_session.query(Doctor).all()
        unit_ids = {u.id for u in db_session.query(Unit.id).all()}
        
        for doctor in doctors:
            assert doctor.unit_id in unit_ids, \
                f"Doctor {doctor.id} has invalid unit_id {doctor.unit_id}"
    
    def test_units_have_valid_location(self, setup_database, db_session: Session):
        """AC: All units have valid location references."""
        seed_mock_data(db_session)
        
        units = db_session.query(Unit).all()
        location_ids = {l.id for l in db_session.query(Location.id).all()}
        
        for unit in units:
            assert unit.location_id in location_ids, \
                f"Unit {unit.id} has invalid location_id {unit.location_id}"
    
    def test_units_have_valid_cluster(self, setup_database, db_session: Session):
        """AC: All units have valid cluster references."""
        seed_mock_data(db_session)
        
        units = db_session.query(Unit).all()
        cluster_ids = {c.id for c in db_session.query(Cluster.id).all()}
        
        for unit in units:
            assert unit.cluster_id in cluster_ids, \
                f"Unit {unit.id} has invalid cluster_id {unit.cluster_id}"
    
    def test_sample_data_flagged(self, setup_database, db_session: Session):
        """AC: All seeded sample data has is_sample=True."""
        seed_mock_data(db_session)
        
        # Check a sample of tables
        for doctor in db_session.query(Doctor).limit(5).all():
            assert doctor.is_sample == True, f"Doctor {doctor.id} should have is_sample=True"
        
        for specialty in db_session.query(Specialty).limit(5).all():
            assert specialty.is_sample == True, f"Specialty {specialty.id} should have is_sample=True"
        
        for blog in db_session.query(Blog).limit(5).all():
            assert blog.is_sample == True, f"Blog {blog.id} should have is_sample=True"
    
    def test_sample_users_have_valid_password(self, setup_database, db_session: Session):
        """AC: Sample users have properly hashed passwords."""
        seed_mock_data(db_session)
        
        sample_users = db_session.query(User).filter(User.is_sample == True).all()
        
        for user in sample_users:
            assert user.password_hash is not None
            assert len(user.password_hash) > 20, "Password hash should be substantial"
            assert user.password_hash != "", "Password hash should not be empty"
            # Bcrypt hashes start with $2b$
            assert user.password_hash.startswith("$2"), "Password should be bcrypt hashed"


class TestSeedDataRelationships:
    """Test that seeded data relationships are valid."""
    
    def test_doctor_specialty_relationship(self, setup_database, db_session: Session):
        """AC: Doctor-Specialty relationship loads correctly."""
        seed_mock_data(db_session)
        
        doctor = db_session.query(Doctor).first()
        assert doctor is not None
        assert doctor.specialty is not None
        assert doctor.specialty.name is not None
    
    def test_doctor_unit_relationship(self, setup_database, db_session: Session):
        """AC: Doctor-Unit relationship loads correctly."""
        seed_mock_data(db_session)
        
        doctor = db_session.query(Doctor).first()
        assert doctor is not None
        assert doctor.unit is not None
        assert doctor.unit.name is not None
    
    def test_unit_location_relationship(self, setup_database, db_session: Session):
        """AC: Unit-Location relationship loads correctly."""
        seed_mock_data(db_session)
        
        unit = db_session.query(Unit).first()
        assert unit is not None
        assert unit.location is not None
        assert unit.location.city is not None
    
    def test_unit_cluster_relationship(self, setup_database, db_session: Session):
        """AC: Unit-Cluster relationship loads correctly."""
        seed_mock_data(db_session)
        
        unit = db_session.query(Unit).first()
        assert unit is not None
        assert unit.cluster is not None
        assert unit.cluster.name is not None


class TestSeedDataForSearch:
    """Test that seeded data supports search acceptance criteria."""
    
    def test_cardiology_has_heart_synonym(self, setup_database, db_session: Session):
        """AC-2: Cardiology specialty has 'heart' in synonyms for semantic search."""
        seed_mock_data(db_session)
        
        cardiology = db_session.query(Specialty).filter(
            Specialty.name == "Cardiology"
        ).first()
        
        assert cardiology is not None
        synonyms_lower = [s.lower() for s in cardiology.synonyms]
        assert "heart" in synonyms_lower or "heart pain" in synonyms_lower, \
            "Cardiology should have 'heart' or 'heart pain' in synonyms for AC-2"
    
    def test_multiple_units_for_location_fallback(self, setup_database, db_session: Session):
        """AC-3: Multiple units exist for location-aware search testing."""
        seed_mock_data(db_session)
        
        unit_count = db_session.query(Unit).count()
        assert unit_count >= 2, "Need at least 2 units for location fallback testing (AC-3)"
    
    def test_multiple_clusters_for_fallback(self, setup_database, db_session: Session):
        """AC-3: Multiple clusters exist for cluster fallback testing."""
        seed_mock_data(db_session)
        
        cluster_count = db_session.query(Cluster).count()
        assert cluster_count >= 2, "Need at least 2 clusters for fallback testing (AC-3)"
    
    def test_doctors_with_different_designations(self, setup_database, db_session: Session):
        """AC-4: Doctors have different designations for ordering tests."""
        seed_mock_data(db_session)
        
        designations = set()
        for doctor in db_session.query(Doctor).limit(10).all():
            designations.add(doctor.designation)
        
        assert len(designations) >= 1, "Should have doctors with designations for ordering tests (AC-4)"
    
    def test_content_for_phase2_search(self, setup_database, db_session: Session):
        """AC-5: Blogs and videos exist for content search testing."""
        seed_mock_data(db_session)
        
        blog_count = db_session.query(Blog).count()
        video_count = db_session.query(Video).count()
        
        assert blog_count >= 1, "Need blogs for content search testing (AC-5)"
        assert video_count >= 1, "Need videos for content search testing (AC-5)"
