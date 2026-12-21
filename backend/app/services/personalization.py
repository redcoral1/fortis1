import logging
from datetime import datetime, timedelta
from typing import List, Optional, Tuple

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

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import (
    User,
    Consent,
    Preference,
    Appointment,
    Booking,
    HealthRecord,
    EngagementEvent,
    Persona,
    Recommendation,
    Notification,
    AudienceCohort,
    Doctor,
    Service,
    Package,
    Blog,
    Video,
    HealthTip,
)

logger = logging.getLogger(__name__)

# Persona types matching the database constraint
PERSONA_TYPES = [
    "Frequent Visitor",
    "Preventive Health Seeker",
    "Chronic Condition Manager",
    "Lapsed User",
]

# Inactivity threshold for lapsed user (30 days)
LAPSED_USER_DAYS = 30


def get_user_consent(db: Session, user_id: int) -> Optional[Consent]:
    """Get user's consent record.
    
    Args:
        db: Database session.
        user_id: User ID.
        
    Returns:
        Consent record or None.
    """
    return db.query(Consent).filter(Consent.user_id == user_id).first()


def get_user_preference(db: Session, user_id: int) -> Optional[Preference]:
    """Get user's preference record.
    
    Args:
        db: Database session.
        user_id: User ID.
        
    Returns:
        Preference record or None.
    """
    return db.query(Preference).filter(Preference.user_id == user_id).first()


def get_user_persona(db: Session, user_id: int) -> Optional[Persona]:
    """Get user's current persona.
    
    Args:
        db: Database session.
        user_id: User ID.
        
    Returns:
        Persona record or None.
    """
    return db.query(Persona).filter(Persona.user_id == user_id).first()


def classify_persona(db: Session, user_id: int) -> Optional[str]:
    """Classify user into a persona based on their activity.
    
    Classification rules (require consent):
    - Frequent Visitor: 3+ appointments in last 90 days
    - Preventive Health Seeker: Health checkup appointments
    - Chronic Condition Manager: Regular visits to same specialty
    - Lapsed User: No activity in 30+ days
    
    Args:
        db: Database session.
        user_id: User ID.
        
    Returns:
        Persona type string or None if consent not granted.
    """
    # Check consent
    consent = get_user_consent(db, user_id)
    if not consent or not consent.personalization_allowed:
        return None
    
    now = datetime.utcnow()
    ninety_days_ago = now - timedelta(days=90)
    thirty_days_ago = now - timedelta(days=LAPSED_USER_DAYS)
    
    # Check for lapsed user first (no activity in 30 days)
    user = db.query(User).filter(User.id == user_id).first()
    if user and user.last_active_at:
        if user.last_active_at < thirty_days_ago:
            return "Lapsed User"
    elif user:
        # Check engagement events
        last_engagement = db.query(EngagementEvent).filter(
            EngagementEvent.user_id == user_id
        ).order_by(EngagementEvent.occurred_at.desc()).first()
        
        if last_engagement and last_engagement.occurred_at < thirty_days_ago:
            return "Lapsed User"
    
    # Count appointments in last 90 days
    recent_appointments = db.query(Appointment).filter(
        Appointment.user_id == user_id,
        Appointment.appointment_at >= ninety_days_ago,
    ).count()
    
    if recent_appointments >= 3:
        return "Frequent Visitor"
    
    # Check for health checkups
    health_checkups = db.query(Appointment).filter(
        Appointment.user_id == user_id,
        Appointment.is_health_checkup == True,
    ).count()
    
    if health_checkups >= 1:
        return "Preventive Health Seeker"
    
    # Check for chronic condition (repeated visits to same specialty)
    specialty_counts = db.query(
        Appointment.specialty_id,
        func.count(Appointment.id).label("count")
    ).filter(
        Appointment.user_id == user_id,
        Appointment.specialty_id.isnot(None),
    ).group_by(Appointment.specialty_id).all()
    
    for specialty_id, count in specialty_counts:
        if count >= 3:
            return "Chronic Condition Manager"
    
    return None


def update_persona(db: Session, user_id: int) -> Optional[Persona]:
    """Update or create user's persona based on classification.
    
    Args:
        db: Database session.
        user_id: User ID.
        
    Returns:
        Updated Persona record or None.
    """
    persona_type = classify_persona(db, user_id)
    if not persona_type:
        return None
    
    existing = get_user_persona(db, user_id)
    if existing:
        existing.persona_type = persona_type
        existing.derived_at = datetime.utcnow()
        db.commit()
        db.refresh(existing)
        return existing
    
    new_persona = Persona(
        user_id=user_id,
        persona_type=persona_type,
        is_sample=False,
    )
    db.add(new_persona)
    db.commit()
    db.refresh(new_persona)
    return new_persona


def get_recommendations_for_user(
    db: Session,
    user_id: int,
    limit: int = 5
) -> List[Recommendation]:
    """Get personalized recommendations for a user.
    
    Args:
        db: Database session.
        user_id: User ID.
        limit: Maximum number of recommendations.
        
    Returns:
        List of Recommendation records.
    """
    consent = get_user_consent(db, user_id)
    if not consent or not consent.personalization_allowed:
        return []
    
    return db.query(Recommendation).filter(
        Recommendation.user_id == user_id
    ).order_by(Recommendation.created_at.desc()).limit(limit).all()


def create_recommendation(
    db: Session,
    user_id: int,
    entity_type: str,
    entity_id: int,
    reason: str
) -> Recommendation:
    """Create a new recommendation for a user.
    
    Args:
        db: Database session.
        user_id: User ID.
        entity_type: Type of entity (doctor, service, package, blog, video, health_tip).
        entity_id: ID of the entity.
        reason: Explanation for the recommendation.
        
    Returns:
        Created Recommendation record.
    """
    recommendation = Recommendation(
        user_id=user_id,
        entity_type=entity_type,
        entity_id=entity_id,
        reason=reason,
        is_sample=False,
    )
    db.add(recommendation)
    db.commit()
    db.refresh(recommendation)
    return recommendation


def process_booking_incomplete(
    db: Session,
    user_id: int,
    booking_id: int
) -> Tuple[List[Recommendation], List[Notification]]:
    """Process incomplete booking event.
    
    Creates recommendations for similar services and a follow-up notification.
    
    Args:
        db: Database session.
        user_id: User ID.
        booking_id: Booking ID.
        
    Returns:
        Tuple of (recommendations, notifications).
    """
    recommendations = []
    notifications = []
    
    consent = get_user_consent(db, user_id)
    if not consent or not consent.personalization_allowed:
        return recommendations, notifications
    
    # Get the incomplete booking
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        return recommendations, notifications
    
    # Recommend similar services if we know the service
    if booking.service_id:
        service = db.query(Service).filter(Service.id == booking.service_id).first()
        if service:
            # Find similar services
            similar_services = db.query(Service).filter(
                Service.id != booking.service_id,
                Service.specialty_id == service.specialty_id,
            ).limit(3).all()
            
            for similar in similar_services:
                rec = create_recommendation(
                    db, user_id, "service", similar.id,
                    f"Similar to your incomplete booking: {service.name}"
                )
                recommendations.append(rec)
    
    # Create notification
    notification = Notification(
        user_id=user_id,
        category="follow-up",
        message="You have an incomplete booking. Would you like to complete it?",
        status="candidate",
        is_sample=False,
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)
    notifications.append(notification)
    
    return recommendations, notifications


def process_booking_cancelled(
    db: Session,
    user_id: int,
    booking_id: int
) -> Tuple[List[Recommendation], List[Notification]]:
    """Process cancelled booking event.
    
    Args:
        db: Database session.
        user_id: User ID.
        booking_id: Booking ID.
        
    Returns:
        Tuple of (recommendations, notifications).
    """
    recommendations = []
    notifications = []
    
    consent = get_user_consent(db, user_id)
    if not consent or not consent.personalization_allowed:
        return recommendations, notifications
    
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        return recommendations, notifications
    
    # Recommend alternative times or similar services
    if booking.doctor_id:
        doctor = db.query(Doctor).filter(Doctor.id == booking.doctor_id).first()
        if doctor:
            rec = create_recommendation(
                db, user_id, "doctor", doctor.id,
                "Book another appointment with this doctor"
            )
            recommendations.append(rec)
    
    return recommendations, notifications


def process_report_available(
    db: Session,
    user_id: int,
    health_record_id: int
) -> Tuple[List[Recommendation], List[Notification]]:
    """Process report available event.
    
    Args:
        db: Database session.
        user_id: User ID.
        health_record_id: Health record ID.
        
    Returns:
        Tuple of (recommendations, notifications).
    """
    recommendations = []
    notifications = []
    
    consent = get_user_consent(db, user_id)
    if not consent or not consent.notification_targeting_allowed:
        return recommendations, notifications
    
    health_record = db.query(HealthRecord).filter(
        HealthRecord.id == health_record_id
    ).first()
    if not health_record:
        return recommendations, notifications
    
    # Create notification for report availability
    notification = Notification(
        user_id=user_id,
        category="test-result",
        message="Your health report is now available for viewing.",
        status="candidate",
        is_sample=False,
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)
    notifications.append(notification)
    
    return recommendations, notifications


def process_repeated_unit_use(
    db: Session,
    user_id: int,
    unit_id: int
) -> Tuple[List[Recommendation], List[Notification]]:
    """Process repeated unit use event.
    
    Args:
        db: Database session.
        user_id: User ID.
        unit_id: Unit ID.
        
    Returns:
        Tuple of (recommendations, notifications).
    """
    recommendations = []
    notifications = []
    
    consent = get_user_consent(db, user_id)
    if not consent or not consent.personalization_allowed:
        return recommendations, notifications
    
    # Update preference if not set
    preference = get_user_preference(db, user_id)
    if preference and preference.preferred_unit_id is None:
        preference.preferred_unit_id = unit_id
        preference.updated_at = datetime.utcnow()
        db.commit()
    
    return recommendations, notifications


def process_evaluate_lifecycle(
    db: Session,
    user_id: int
) -> Tuple[List[Recommendation], List[Notification]]:
    """Evaluate user lifecycle and create appropriate recommendations/notifications.
    
    Args:
        db: Database session.
        user_id: User ID.
        
    Returns:
        Tuple of (recommendations, notifications).
    """
    recommendations = []
    notifications = []
    
    consent = get_user_consent(db, user_id)
    if not consent:
        return recommendations, notifications
    
    # Update persona
    persona = update_persona(db, user_id)
    
    if persona and persona.persona_type == "Lapsed User":
        if consent.notification_targeting_allowed:
            # Create re-engagement notification
            notification = Notification(
                user_id=user_id,
                category="re-engagement",
                message="We miss you! Book your next appointment and stay on top of your health.",
                status="candidate",
                is_sample=False,
            )
            db.add(notification)
            db.commit()
            db.refresh(notification)
            notifications.append(notification)
    
    elif persona and persona.persona_type == "Preventive Health Seeker":
        if consent.personalization_allowed:
            # Recommend health checkup packages
            packages = db.query(Package).filter(
                Package.name.ilike("%checkup%")
            ).limit(3).all()
            
            for pkg in packages:
                rec = create_recommendation(
                    db, user_id, "package", pkg.id,
                    "Recommended for your preventive health focus"
                )
                recommendations.append(rec)
    
    return recommendations, notifications


def get_user_notifications(
    db: Session,
    user_id: int,
    limit: int = 20
) -> Tuple[List[Notification], int]:
    """Get notifications for a user.
    
    Args:
        db: Database session.
        user_id: User ID.
        limit: Maximum number of notifications to return.
        
    Returns:
        Tuple of (notifications, total_count).
    """
    query = db.query(Notification).filter(Notification.user_id == user_id)
    
    total = query.count()
    notifications = query.order_by(
        Notification.created_at.desc()
    ).limit(limit).all()
    
    return notifications, total


def get_home_content(
    db: Session,
    user_id: int
) -> dict:
    """Get personalized home content for a user.
    
    Args:
        db: Database session.
        user_id: User ID.
        
    Returns:
        Dict with personalization_enabled, persona, recommendations, blogs, videos, health_tips, sample_data.
    """
    consent = get_user_consent(db, user_id)
    personalization_enabled = consent.personalization_allowed if consent else False
    
    persona = None
    recommendations = []
    
    if personalization_enabled:
        persona_record = get_user_persona(db, user_id)
        persona = persona_record.persona_type if persona_record else None
        recommendations = get_recommendations_for_user(db, user_id, limit=5)
    
    # Get sample content (always available)
    blogs = db.query(Blog).order_by(Blog.id).limit(5).all()
    videos = db.query(Video).order_by(Video.id).limit(5).all()
    health_tips = db.query(HealthTip).order_by(HealthTip.id).limit(5).all()
    
    # Check if any sample data is present
    sample_data = any(
        item.is_sample for item in (blogs + videos + health_tips)
        if hasattr(item, 'is_sample')
    )
    
    return {
        "personalization_enabled": personalization_enabled,
        "persona": persona,
        "recommendations": recommendations,
        "blogs": blogs,
        "videos": videos,
        "health_tips": health_tips,
        "sample_data": sample_data,
    }
