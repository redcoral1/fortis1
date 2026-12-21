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

from sqlalchemy import JSON
from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    BigInteger,
    String,
    Text,
    Float,
    CheckConstraint,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class User(Base):
    """User accounts with role and stable customer identifier."""
    __tablename__ = "fortis_users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    email: Mapped[str] = mapped_column(String(320), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(20), nullable=False, default="user")
    unique_customer_id: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    last_active_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        CheckConstraint("role IN ('user', 'admin')", name="ck_user_role"),
    )

    # Relationships
    refresh_tokens: Mapped[List["RefreshToken"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    password_reset_tokens: Mapped[List["PasswordResetToken"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    appointments: Mapped[List["Appointment"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    bookings: Mapped[List["Booking"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    searches: Mapped[List["SearchHistory"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    clickstream_events: Mapped[List["ClickstreamEvent"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    health_records: Mapped[List["HealthRecord"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    engagement_events: Mapped[List["EngagementEvent"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    recommendations: Mapped[List["Recommendation"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    notifications: Mapped[List["Notification"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    demographic: Mapped[Optional["Demographic"]] = relationship(back_populates="user", uselist=False, cascade="all, delete-orphan")
    consent: Mapped[Optional["Consent"]] = relationship(back_populates="user", uselist=False, cascade="all, delete-orphan")
    preference: Mapped[Optional["Preference"]] = relationship(back_populates="user", uselist=False, cascade="all, delete-orphan")
    persona: Mapped[Optional["Persona"]] = relationship(back_populates="user", uselist=False, cascade="all, delete-orphan")


class RefreshToken(Base):
    """Refresh-token hashes for rotation and logout."""
    __tablename__ = "fortis_refresh_tokens"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    user: Mapped["User"] = relationship(back_populates="refresh_tokens")


class PasswordResetToken(Base):
    """Hashed, expiring, single-use password-reset tokens."""
    __tablename__ = "fortis_password_reset_tokens"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    used_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    user: Mapped["User"] = relationship(back_populates="password_reset_tokens")


class Cluster(Base):
    """Sample Fortis location clusters for search fallback."""
    __tablename__ = "fortis_clusters"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    units: Mapped[List["Unit"]] = relationship(back_populates="cluster")


class Location(Base):
    """Sample geographic locations for the catalog."""
    __tablename__ = "fortis_locations"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    state: Mapped[str] = mapped_column(String(100), nullable=False)
    country: Mapped[str] = mapped_column(String(100), nullable=False, default="India")
    latitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    longitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    units: Mapped[List["Unit"]] = relationship(back_populates="location")


class Unit(Base):
    """Sample hospital units with cluster and location."""
    __tablename__ = "fortis_units"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    location_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_locations.id"), nullable=False)
    cluster_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_clusters.id"), nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    location: Mapped["Location"] = relationship(back_populates="units")
    cluster: Mapped["Cluster"] = relationship(back_populates="units")
    doctors: Mapped[List["Doctor"]] = relationship(back_populates="unit")


class Specialty(Base):
    """Sample specialties and departments with search terms."""
    __tablename__ = "fortis_specialties"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(150), unique=True, nullable=False)
    synonyms: Mapped[List[str]] = mapped_column(ARRAY(Text).with_variant(JSON(), "sqlite"), nullable=False, default=list)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    doctors: Mapped[List["Doctor"]] = relationship(back_populates="specialty")
    services: Mapped[List["Service"]] = relationship(back_populates="specialty")
    packages: Mapped[List["Package"]] = relationship(back_populates="specialty")


class Doctor(Base):
    """Sample doctor profiles for catalog search and recommendations."""
    __tablename__ = "fortis_doctors"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    specialty_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_specialties.id"), nullable=False)
    unit_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_units.id"), nullable=False)
    designation: Mapped[str] = mapped_column(String(150), nullable=False)
    search_terms: Mapped[List[str]] = mapped_column(ARRAY(Text).with_variant(JSON(), "sqlite"), nullable=False, default=list)
    online_consultation: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    specialty: Mapped["Specialty"] = relationship(back_populates="doctors")
    unit: Mapped["Unit"] = relationship(back_populates="doctors")


class Service(Base):
    """Sample healthcare services and their search associations."""
    __tablename__ = "fortis_services"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    specialty_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_specialties.id"), nullable=True)
    unit_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_units.id"), nullable=True)
    search_terms: Mapped[List[str]] = mapped_column(ARRAY(Text).with_variant(JSON(), "sqlite"), nullable=False, default=list)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    specialty: Mapped[Optional["Specialty"]] = relationship(back_populates="services")


class Package(Base):
    """Sample health and care packages."""
    __tablename__ = "fortis_packages"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    specialty_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_specialties.id"), nullable=True)
    unit_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_units.id"), nullable=True)
    search_terms: Mapped[List[str]] = mapped_column(ARRAY(Text).with_variant(JSON(), "sqlite"), nullable=False, default=list)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    specialty: Mapped[Optional["Specialty"]] = relationship(back_populates="packages")


class Blog(Base):
    """Sample blog content for personalized display and content search."""
    __tablename__ = "fortis_blogs"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), nullable=False)
    summary: Mapped[str] = mapped_column(Text, nullable=False)
    topic: Mapped[str] = mapped_column(String(150), nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class Video(Base):
    """Sample video content for personalized display and content search."""
    __tablename__ = "fortis_videos"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), nullable=False)
    summary: Mapped[str] = mapped_column(Text, nullable=False)
    topic: Mapped[str] = mapped_column(String(150), nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class HealthTip(Base):
    """Sample health tips for home-screen discovery."""
    __tablename__ = "fortis_health_tips"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    topic: Mapped[str] = mapped_column(String(150), nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)


class Demographic(Base):
    """Fictional demographic attributes for consent-controlled persona rules."""
    __tablename__ = "fortis_demographics"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), unique=True, nullable=False)
    age_band: Mapped[str] = mapped_column(String(30), nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    user: Mapped["User"] = relationship(back_populates="demographic")


class Consent(Base):
    """Records user consent for personalization and notification targeting."""
    __tablename__ = "fortis_consents"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), unique=True, nullable=False)
    personalization_allowed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    notification_targeting_allowed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    user: Mapped["User"] = relationship(back_populates="consent")


class Preference(Base):
    """User's preferred unit and online-consultation preference."""
    __tablename__ = "fortis_preferences"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), unique=True, nullable=False)
    preferred_unit_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_units.id"), nullable=True)
    online_consultation_preferred: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)

    user: Mapped["User"] = relationship(back_populates="preference")


class Appointment(Base):
    """Sample and application appointment history."""
    __tablename__ = "fortis_appointments"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=False)
    unique_customer_id: Mapped[str] = mapped_column(String(64), nullable=False)
    doctor_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_doctors.id"), nullable=True)
    specialty_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_specialties.id"), nullable=True)
    unit_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_units.id"), nullable=True)
    appointment_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False)
    is_health_checkup: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    user: Mapped["User"] = relationship(back_populates="appointments")


class Booking(Base):
    """Sample booking history and booking lifecycle states."""
    __tablename__ = "fortis_bookings"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=False)
    unique_customer_id: Mapped[str] = mapped_column(String(64), nullable=False)
    doctor_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_doctors.id"), nullable=True)
    service_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_services.id"), nullable=True)
    unit_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_units.id"), nullable=True)
    status: Mapped[str] = mapped_column(String(30), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    is_health_checkup: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    user: Mapped["User"] = relationship(back_populates="bookings")


class SearchHistory(Base):
    """Records search queries for relevance and consent-controlled personalization."""
    __tablename__ = "fortis_search_history"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=True)
    query_text: Mapped[str] = mapped_column(String(500), nullable=False)
    preferred_unit_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_units.id"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    user: Mapped[Optional["User"]] = relationship(back_populates="searches")
    clickstream_events: Mapped[List["ClickstreamEvent"]] = relationship(back_populates="search_history", cascade="all, delete-orphan")


class ClickstreamEvent(Base):
    """Records result interactions associated with user and search."""
    __tablename__ = "fortis_clickstream_events"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=True)
    search_history_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_search_history.id"), nullable=True)
    event_type: Mapped[str] = mapped_column(String(30), nullable=False)
    entity_type: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    entity_id: Mapped[Optional[int]] = mapped_column(BigInteger, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    user: Mapped[Optional["User"]] = relationship(back_populates="clickstream_events")
    search_history: Mapped[Optional["SearchHistory"]] = relationship(back_populates="clickstream_events")


class HealthRecord(Base):
    """Fictional report and health-record metadata."""
    __tablename__ = "fortis_health_records"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=False)
    record_type: Mapped[str] = mapped_column(String(80), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False)
    available_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    user: Mapped["User"] = relationship(back_populates="health_records")


class EngagementEvent(Base):
    """Sample engagement activity for persona and inactivity rules."""
    __tablename__ = "fortis_engagement_events"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=False)
    event_type: Mapped[str] = mapped_column(String(80), nullable=False)
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    user: Mapped["User"] = relationship(back_populates="engagement_events")


class Persona(Base):
    """Current consent-dependent persona classification for a user."""
    __tablename__ = "fortis_personas"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), unique=True, nullable=False)
    persona_type: Mapped[str] = mapped_column(String(50), nullable=False)
    derived_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    __table_args__ = (
        CheckConstraint(
            "persona_type IN ('Frequent Visitor', 'Preventive Health Seeker', 'Chronic Condition Manager', 'Lapsed User')",
            name="ck_persona_type"
        ),
    )

    user: Mapped["User"] = relationship(back_populates="persona")


class Recommendation(Base):
    """Computed, consent-controlled content and service suggestions."""
    __tablename__ = "fortis_recommendations"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=False)
    entity_type: Mapped[str] = mapped_column(String(30), nullable=False)
    entity_id: Mapped[int] = mapped_column(BigInteger, nullable=False)
    reason: Mapped[str] = mapped_column(String(250), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    user: Mapped["User"] = relationship(back_populates="recommendations")


class AudienceCohort(Base):
    """Non-PII cohort definitions for notification targeting."""
    __tablename__ = "fortis_audience_cohorts"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    rule_type: Mapped[str] = mapped_column(String(80), nullable=False)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    notifications: Mapped[List["Notification"]] = relationship(back_populates="cohort")


class Notification(Base):
    """Targeted notification candidates and notification history."""
    __tablename__ = "fortis_notifications"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_users.id"), nullable=True)
    cohort_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("fortis_audience_cohorts.id"), nullable=True)
    category: Mapped[str] = mapped_column(String(80), nullable=False)
    message: Mapped[str] = mapped_column(String(500), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="candidate")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, default=datetime.utcnow)
    is_sample: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    user: Mapped[Optional["User"]] = relationship(back_populates="notifications")
    cohort: Mapped[Optional["AudienceCohort"]] = relationship(back_populates="notifications")
