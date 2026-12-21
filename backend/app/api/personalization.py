from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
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

from app.database import get_db
from app.models import User, Consent, Preference
from app.schemas.personalization import (
    ConsentRequest,
    ConsentResponse,
    PreferencesRequest,
    PreferencesResponse,
    HomeResponse,
    PersonalizationEventRequest,
    PersonalizationEventResponse,
    RecommendationItem,
    NotificationItem,
    SearchItemBrief,
    HealthTipItem,
)
from app.api.auth import get_current_user
from app.services.personalization import (
    get_user_consent,
    get_user_preference,
    get_home_content,
    process_booking_incomplete,
    process_booking_cancelled,
    process_report_available,
    process_repeated_unit_use,
    process_evaluate_lifecycle,
)

router = APIRouter(prefix="/api", tags=["Personalization"])


@router.get("/consent", response_model=ConsentResponse)
def get_consent(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ConsentResponse:
    """Read the authenticated user's current consent.
    
    Args:
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        ConsentResponse with current consent values.
    """
    consent = get_user_consent(db, current_user.id)
    
    if not consent:
        # Return default consent values if no record exists
        return ConsentResponse(
            personalization_allowed=False,
            notification_targeting_allowed=False,
            updated_at=current_user.created_at,
        )
    
    return ConsentResponse(
        personalization_allowed=consent.personalization_allowed,
        notification_targeting_allowed=consent.notification_targeting_allowed,
        updated_at=consent.updated_at,
    )


@router.put("/consent", response_model=ConsentResponse)
def update_consent(
    request: ConsentRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ConsentResponse:
    """Set personalization and notification-targeting consent.
    
    Args:
        request: Consent request with personalization and notification targeting flags.
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        ConsentResponse with updated consent values.
    """
    from datetime import datetime
    
    consent = get_user_consent(db, current_user.id)
    
    if consent:
        consent.personalization_allowed = request.personalization_allowed
        consent.notification_targeting_allowed = request.notification_targeting_allowed
        consent.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(consent)
    else:
        consent = Consent(
            user_id=current_user.id,
            personalization_allowed=request.personalization_allowed,
            notification_targeting_allowed=request.notification_targeting_allowed,
        )
        db.add(consent)
        db.commit()
        db.refresh(consent)
    
    return ConsentResponse(
        personalization_allowed=consent.personalization_allowed,
        notification_targeting_allowed=consent.notification_targeting_allowed,
        updated_at=consent.updated_at,
    )


@router.get("/preferences", response_model=PreferencesResponse)
def get_preferences(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PreferencesResponse:
    """Read the authenticated user's search preferences.
    
    Args:
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        PreferencesResponse with user preferences.
    """
    preference = get_user_preference(db, current_user.id)
    
    if not preference:
        return PreferencesResponse(
            preferred_unit_id=None,
            online_consultation_preferred=False,
        )
    
    return PreferencesResponse(
        preferred_unit_id=preference.preferred_unit_id,
        online_consultation_preferred=preference.online_consultation_preferred,
    )


@router.put("/preferences", response_model=PreferencesResponse)
def update_preferences(
    request: PreferencesRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PreferencesResponse:
    """Update the authenticated user's preferred unit and online preference.
    
    Args:
        request: Preferences request with preferred unit and online consultation flag.
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        PreferencesResponse with updated preferences.
    """
    from datetime import datetime
    
    preference = get_user_preference(db, current_user.id)
    
    if preference:
        preference.preferred_unit_id = request.preferred_unit_id
        preference.online_consultation_preferred = request.online_consultation_preferred
        preference.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(preference)
    else:
        preference = Preference(
            user_id=current_user.id,
            preferred_unit_id=request.preferred_unit_id,
            online_consultation_preferred=request.online_consultation_preferred,
        )
        db.add(preference)
        db.commit()
        db.refresh(preference)
    
    return PreferencesResponse(
        preferred_unit_id=preference.preferred_unit_id,
        online_consultation_preferred=preference.online_consultation_preferred,
    )


@router.get("/home", response_model=HomeResponse)
def get_home(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> HomeResponse:
    """Get consent-appropriate home content and recommendations.
    
    Args:
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        HomeResponse with personalized content and recommendations.
    """
    from app.models import Blog, Video, HealthTip
    
    content = get_home_content(db, current_user.id)
    
    # Convert recommendations to response format
    recommendations = [
        RecommendationItem(
            id=r.id,
            entity_type=r.entity_type,
            entity_id=r.entity_id,
            title=_get_entity_title(db, r.entity_type, r.entity_id),
            reason=r.reason,
            is_sample=r.is_sample,
        )
        for r in content["recommendations"]
    ]
    
    # Convert blogs to SearchItemBrief format
    blogs = [
        SearchItemBrief(
            id=b.id,
            name=b.title,
            category="blog",
            description=b.summary or "",
            location_name="",
            unit_id=None,
            designation=None,
            is_sample=b.is_sample,
        )
        for b in content["blogs"]
    ]
    
    # Convert videos to SearchItemBrief format
    videos = [
        SearchItemBrief(
            id=v.id,
            name=v.title,
            category="video",
            description=v.summary or "",
            location_name="",
            unit_id=None,
            designation=None,
            is_sample=v.is_sample,
        )
        for v in content["videos"]
    ]
    
    # Convert health tips to response format
    health_tips = [
        HealthTipItem(
            id=h.id,
            title=h.title,
            body=h.body,
            topic=h.topic,
            is_sample=h.is_sample,
        )
        for h in content["health_tips"]
    ]
    
    return HomeResponse(
        personalization_enabled=content["personalization_enabled"],
        persona=content["persona"],
        recommendations=recommendations,
        blogs=blogs,
        videos=videos,
        health_tips=health_tips,
        sample_data=content["sample_data"],
    )


def _get_entity_title(db: Session, entity_type: str, entity_id: int) -> str:
    """Get the title for a recommended entity.
    
    Args:
        db: Database session.
        entity_type: Type of entity (doctor, service, package, blog, video, health_tip).
        entity_id: ID of the entity.
        
    Returns:
        Title string for the entity.
    """
    from app.models import Doctor, Service, Package, Blog, Video, HealthTip
    
    if entity_type == "doctor":
        doctor = db.query(Doctor).filter(Doctor.id == entity_id).first()
        return doctor.name if doctor else "Unknown Doctor"
    elif entity_type == "service":
        service = db.query(Service).filter(Service.id == entity_id).first()
        return service.name if service else "Unknown Service"
    elif entity_type == "package":
        pkg = db.query(Package).filter(Package.id == entity_id).first()
        return pkg.name if pkg else "Unknown Package"
    elif entity_type == "blog":
        blog = db.query(Blog).filter(Blog.id == entity_id).first()
        return blog.title if blog else "Unknown Blog"
    elif entity_type == "video":
        video = db.query(Video).filter(Video.id == entity_id).first()
        return video.title if video else "Unknown Video"
    elif entity_type == "health_tip":
        tip = db.query(HealthTip).filter(HealthTip.id == entity_id).first()
        return tip.title if tip else "Unknown Health Tip"
    else:
        return "Unknown"


@router.post("/personalization/events", response_model=PersonalizationEventResponse)
def record_personalization_event(
    request: PersonalizationEventRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PersonalizationEventResponse:
    """Record a supported event and evaluate consent-controlled responses.
    
    Args:
        request: Personalization event request.
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        PersonalizationEventResponse with event outcome.
    """
    recommendations = []
    notification_candidates = []
    personalization_applied = False
    
    consent = get_user_consent(db, current_user.id)
    
    if request.event_type == "booking_incomplete" and request.booking_id:
        recs, notifs = process_booking_incomplete(db, current_user.id, request.booking_id)
        recommendations = recs
        notification_candidates = notifs
        personalization_applied = len(recs) > 0 or len(notifs) > 0
    
    elif request.event_type == "booking_cancelled" and request.booking_id:
        recs, notifs = process_booking_cancelled(db, current_user.id, request.booking_id)
        recommendations = recs
        notification_candidates = notifs
        personalization_applied = len(recs) > 0 or len(notifs) > 0
    
    elif request.event_type == "report_available" and request.health_record_id:
        recs, notifs = process_report_available(db, current_user.id, request.health_record_id)
        recommendations = recs
        notification_candidates = notifs
        personalization_applied = len(recs) > 0 or len(notifs) > 0
    
    elif request.event_type == "online_consultation_preferred":
        preference = get_user_preference(db, current_user.id)
        if preference:
            preference.online_consultation_preferred = True
            from datetime import datetime
            preference.updated_at = datetime.utcnow()
            db.commit()
        else:
            new_preference = Preference(
                user_id=current_user.id,
                online_consultation_preferred=True,
            )
            db.add(new_preference)
            db.commit()
        personalization_applied = True
    
    elif request.event_type == "repeated_unit_use" and request.unit_id:
        recs, notifs = process_repeated_unit_use(db, current_user.id, request.unit_id)
        recommendations = recs
        notification_candidates = notifs
        personalization_applied = True
    
    elif request.event_type == "evaluate_lifecycle":
        recs, notifs = process_evaluate_lifecycle(db, current_user.id)
        recommendations = recs
        notification_candidates = notifs
        personalization_applied = len(recs) > 0 or len(notifs) > 0
    
    # Convert to response format
    rec_items = [
        RecommendationItem(
            id=r.id,
            entity_type=r.entity_type,
            entity_id=r.entity_id,
            title=_get_entity_title(db, r.entity_type, r.entity_id),
            reason=r.reason,
            is_sample=r.is_sample,
        )
        for r in recommendations
    ]
    
    notif_items = [
        NotificationItem(
            id=n.id,
            category=n.category,
            message=n.message,
            status=n.status,
            created_at=n.created_at,
            is_sample=n.is_sample,
        )
        for n in notification_candidates
    ]
    
    return PersonalizationEventResponse(
        event_type=request.event_type,
        personalization_applied=personalization_applied,
        recommendations=rec_items,
        notification_candidates=notif_items,
    )
