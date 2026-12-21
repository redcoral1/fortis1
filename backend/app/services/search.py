import logging
import re
import time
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

from sqlalchemy import or_, and_
from sqlalchemy.orm import Session

from app.models import (
    Doctor,
    Specialty,
    Service,
    Package,
    Blog,
    Video,
    Unit,
    Location,
    SearchHistory,
    ClickstreamEvent,
    User,
    Appointment,
    Booking,
)
from app.services.bedrock import get_semantic_associations
from app.services.metrics import SearchTimer, emit_search_count, emit_click_metric

logger = logging.getLogger(__name__)

# Common typo corrections mapping
TYPO_CORRECTIONS = {
    "cardiologist": "cardiology",
    "cardiologist": "cardiologist",
    "hart": "heart",
    "hart pain": "heart pain",
    "hert": "heart",
    "hert pain": "heart pain",
    "docter": "doctor",
    "docters": "doctors",
    "physcian": "physician",
    "physcians": "physicians",
    "spcialist": "specialist",
    "spcialists": "specialists",
    "dibetes": "diabetes",
    "dibetic": "diabetic",
    "hyprtension": "hypertension",
    "hyprtensive": "hypertensive",
    "orthpedic": "orthopedic",
    "orthpedics": "orthopedics",
    "nurology": "neurology",
    "nurologist": "neurologist",
    "gastro": "gastroenterology",
    "gastroenterology": "gastroenterology",
    "pedatric": "pediatric",
    "pedatrics": "pediatrics",
    "dermatology": "dermatology",
    "dermatologist": "dermatologist",
}

# Semantic associations for common health queries
SEMANTIC_ASSOCIATIONS = {
    "heart pain": ["cardiology", "cardiac", "heart", "cardiovascular"],
    "chest pain": ["cardiology", "cardiac", "emergency"],
    "heart attack": ["cardiology", "cardiac", "emergency"],
    "heart": ["cardiology", "cardiac"],
    "cardiac": ["cardiology", "heart"],
    "diabetes": ["endocrinology", "diabetic", "endocrinologist"],
    "diabetic": ["endocrinology", "diabetes"],
    "blood sugar": ["endocrinology", "diabetes"],
    "blood pressure": ["cardiology", "hypertension"],
    "hypertension": ["cardiology", "blood pressure"],
    "high bp": ["cardiology", "hypertension"],
    "bp": ["cardiology", "hypertension"],
    "joint pain": ["orthopedics", "rheumatology"],
    "knee pain": ["orthopedics", "joint"],
    "back pain": ["orthopedics", "spine"],
    "spine": ["orthopedics", "neurology"],
    "headache": ["neurology", "migraine"],
    "migraine": ["neurology", "headache"],
    "skin": ["dermatology", "skin"],
    "acne": ["dermatology", "skin"],
    "rash": ["dermatology", "skin"],
    "stomach": ["gastroenterology", "gastro"],
    "digestive": ["gastroenterology", "gastro"],
    "stomach pain": ["gastroenterology", "gastro"],
    "kidney": ["nephrology", "urology"],
    "urine": ["urology", "nephrology"],
    "cancer": ["oncology", "cancer"],
    "tumor": ["oncology", "cancer"],
    "children": ["pediatrics", "pediatric"],
    "kids": ["pediatrics", "pediatric"],
    "baby": ["pediatrics", "pediatric"],
    "pregnancy": ["obstetrics", "gynecology", "maternity"],
    "pregnant": ["obstetrics", "gynecology"],
    "women": ["gynecology", "obstetrics"],
    "eye": ["ophthalmology", "eye"],
    "vision": ["ophthalmology", "eye"],
    "ear": ["ent", "otolaryngology"],
    "nose": ["ent", "otolaryngology"],
    "throat": ["ent", "otolaryngology"],
    "ent": ["otolaryngology", "ent"],
    "allergy": ["immunology", "allergy"],
    "asthma": ["pulmonology", "respiratory"],
    "lung": ["pulmonology", "respiratory"],
    "breathing": ["pulmonology", "respiratory"],
    "mental": ["psychiatry", "psychology", "mental health"],
    "depression": ["psychiatry", "psychology", "mental health"],
    "anxiety": ["psychiatry", "psychology", "mental health"],
    "stress": ["psychiatry", "psychology", "mental health"],
    "sleep": ["sleep medicine", "pulmonology"],
    "insomnia": ["sleep medicine", "psychiatry"],
    "weight": ["bariatric", "nutrition", "endocrinology"],
    "obesity": ["bariatric", "endocrinology"],
    "weight loss": ["bariatric", "nutrition"],
    "checkup": ["health checkup", "preventive"],
    "health check": ["health checkup", "preventive"],
    "full body": ["health checkup", "full body checkup"],
    "master": ["health checkup", "master health checkup"],
    "executive": ["health checkup", "executive health checkup"],
}


def correct_typos(query: str) -> str:
    """Apply common typo corrections to a search query.
    
    Args:
        query: The original search query.
        
    Returns:
        Query with common typos corrected.
    """
    query_lower = query.lower().strip()
    words = query_lower.split()
    corrected_words = []
    
    for word in words:
        if word in TYPO_CORRECTIONS:
            corrected_words.append(TYPO_CORRECTIONS[word])
        else:
            corrected_words.append(word)
    
    corrected = " ".join(corrected_words)
    
    # Also check the full phrase
    if query_lower in TYPO_CORRECTIONS:
        return TYPO_CORRECTIONS[query_lower]
    
    return corrected


def get_search_terms(query: str) -> List[str]:
    """Extract search terms from a query, including semantic associations.
    
    Args:
        query: The search query.
        
    Returns:
        List of search terms to match against.
    """
    query_lower = query.lower().strip()
    terms = [query_lower]
    
    # Add individual words
    words = query_lower.split()
    terms.extend(words)
    
    # Add semantic associations
    for key, associations in SEMANTIC_ASSOCIATIONS.items():
        if key in query_lower:
            terms.extend(associations)
    
    # Try Bedrock semantic assist (screened, query text only)
    try:
        bedrock_associations = get_semantic_associations(query)
        if bedrock_associations:
            terms.extend([a.lower() for a in bedrock_associations])
    except Exception as e:
        logger.debug(f"Bedrock semantic assist unavailable: {e}")
    
    # Remove duplicates while preserving order
    seen = set()
    unique_terms = []
    for term in terms:
        if term not in seen:
            seen.add(term)
            unique_terms.append(term)
    
    return unique_terms


def search_doctors(
    db: Session,
    search_terms: List[str],
    preferred_unit_id: Optional[int] = None,
    user_id: Optional[int] = None,
) -> List[dict]:
    """Search doctors matching the given terms.
    
    Ordering: preferred unit first, then cluster, then other locations.
    Within same unit: designation, then alphabetical by name.
    
    Args:
        db: Database session.
        search_terms: List of terms to search for.
        preferred_unit_id: User's preferred unit for location-aware ranking.
        user_id: Optional user ID for personalization.
        
    Returns:
        List of doctor dictionaries.
    """
    query = db.query(Doctor).join(Unit).join(Location).join(Specialty)
    
    # Build search conditions
    conditions = []
    for term in search_terms:
        term_pattern = f"%{term}%"
        conditions.append(
            or_(
                Doctor.name.ilike(term_pattern),
                Doctor.designation.ilike(term_pattern),
                Doctor.search_terms.any(term),
                Specialty.name.ilike(term_pattern),
                Specialty.synonyms.any(term),
            )
        )
    
    if conditions:
        query = query.filter(or_(*conditions))
    
    doctors = query.all()
    
    # Get user's appointment history for personalization
    user_appointment_counts = {}
    if user_id:
        from sqlalchemy import func
        appointment_counts = db.query(
            Appointment.doctor_id,
            func.count(Appointment.id).label("count")
        ).filter(
            Appointment.user_id == user_id,
            Appointment.doctor_id.isnot(None),
        ).group_by(Appointment.doctor_id).all()
        
        user_appointment_counts = {d: c for d, c in appointment_counts}
    
    # Sort doctors
    def sort_key(doctor):
        # Location priority: preferred unit (0), cluster (1), other (2)
        if preferred_unit_id and doctor.unit_id == preferred_unit_id:
            location_priority = 0
        elif preferred_unit_id:
            # Check if in same cluster
            preferred_unit = db.query(Unit).filter(Unit.id == preferred_unit_id).first()
            if preferred_unit and doctor.unit.cluster_id == preferred_unit.cluster_id:
                location_priority = 1
            else:
                location_priority = 2
        else:
            location_priority = 2
        
        # Designation priority (senior first)
        designation_priority = 0
        designation_lower = doctor.designation.lower() if doctor.designation else ""
        if "consultant" in designation_lower:
            designation_priority = 0
        elif "senior" in designation_lower:
            designation_priority = 1
        elif "specialist" in designation_lower:
            designation_priority = 2
        else:
            designation_priority = 3
        
        # Personalization: doctors with recent/frequent history
        appointment_count = user_appointment_counts.get(doctor.id, 0)
        personalization_boost = 0 if appointment_count > 0 else 1
        
        return (location_priority, personalization_boost, designation_priority, doctor.name.lower())
    
    sorted_doctors = sorted(doctors, key=sort_key)
    
    results = []
    for doctor in sorted_doctors:
        unit = doctor.unit
        location = unit.location if unit else None
        location_name = f"{location.city}, {location.state}" if location else ""
        
        results.append({
            "id": doctor.id,
            "name": doctor.name,
            "category": "doctor",
            "description": f"{doctor.designation} - {doctor.specialty.name if doctor.specialty else 'General'}",
            "location_name": location_name,
            "unit_id": doctor.unit_id,
            "designation": doctor.designation,
            "is_sample": doctor.is_sample,
        })
    
    return results


def search_specialties(
    db: Session,
    search_terms: List[str],
) -> List[dict]:
    """Search specialties matching the given terms.
    
    Args:
        db: Database session.
        search_terms: List of terms to search for.
        
    Returns:
        List of specialty dictionaries.
    """
    query = db.query(Specialty)
    
    conditions = []
    for term in search_terms:
        term_pattern = f"%{term}%"
        conditions.append(
            or_(
                Specialty.name.ilike(term_pattern),
                Specialty.synonyms.any(term),
            )
        )
    
    if conditions:
        query = query.filter(or_(*conditions))
    
    specialties = query.order_by(Specialty.name).all()
    
    results = []
    for specialty in specialties:
        results.append({
            "id": specialty.id,
            "name": specialty.name,
            "category": "specialty",
            "description": specialty.name,
            "location_name": "",
            "unit_id": None,
            "designation": None,
            "is_sample": specialty.is_sample,
        })
    
    return results


def search_services(
    db: Session,
    search_terms: List[str],
    preferred_unit_id: Optional[int] = None,
) -> List[dict]:
    """Search services matching the given terms.
    
    Args:
        db: Database session.
        search_terms: List of terms to search for.
        preferred_unit_id: User's preferred unit for location-aware ranking.
        
    Returns:
        List of service dictionaries.
    """
    query = db.query(Service).outerjoin(Specialty).outerjoin(Unit).outerjoin(Location)
    
    conditions = []
    for term in search_terms:
        term_pattern = f"%{term}%"
        conditions.append(
            or_(
                Service.name.ilike(term_pattern),
                Service.description.ilike(term_pattern),
                Service.search_terms.any(term),
                Specialty.name.ilike(term_pattern),
            )
        )
    
    if conditions:
        query = query.filter(or_(*conditions))
    
    services = query.all()
    
    # Sort by location priority
    def sort_key(service):
        if preferred_unit_id and service.unit_id == preferred_unit_id:
            return (0, service.name.lower())
        elif preferred_unit_id and service.unit_id:
            preferred_unit = db.query(Unit).filter(Unit.id == preferred_unit_id).first()
            service_unit = db.query(Unit).filter(Unit.id == service.unit_id).first()
            if preferred_unit and service_unit and preferred_unit.cluster_id == service_unit.cluster_id:
                return (1, service.name.lower())
        return (2, service.name.lower())
    
    sorted_services = sorted(services, key=sort_key)
    
    results = []
    for service in sorted_services:
        unit = service.unit if service.unit_id else None
        location = unit.location if unit else None
        location_name = f"{location.city}, {location.state}" if location else ""
        
        results.append({
            "id": service.id,
            "name": service.name,
            "category": "service",
            "description": service.description or "",
            "location_name": location_name,
            "unit_id": service.unit_id,
            "designation": None,
            "is_sample": service.is_sample,
        })
    
    return results


def search_packages(
    db: Session,
    search_terms: List[str],
    preferred_unit_id: Optional[int] = None,
) -> List[dict]:
    """Search packages matching the given terms.
    
    Args:
        db: Database session.
        search_terms: List of terms to search for.
        preferred_unit_id: User's preferred unit for location-aware ranking.
        
    Returns:
        List of package dictionaries.
    """
    query = db.query(Package).outerjoin(Specialty).outerjoin(Unit).outerjoin(Location)
    
    conditions = []
    for term in search_terms:
        term_pattern = f"%{term}%"
        conditions.append(
            or_(
                Package.name.ilike(term_pattern),
                Package.description.ilike(term_pattern),
                Package.search_terms.any(term),
                Specialty.name.ilike(term_pattern),
            )
        )
    
    if conditions:
        query = query.filter(or_(*conditions))
    
    packages = query.all()
    
    # Sort by location priority
    def sort_key(pkg):
        if preferred_unit_id and pkg.unit_id == preferred_unit_id:
            return (0, pkg.name.lower())
        elif preferred_unit_id and pkg.unit_id:
            preferred_unit = db.query(Unit).filter(Unit.id == preferred_unit_id).first()
            pkg_unit = db.query(Unit).filter(Unit.id == pkg.unit_id).first()
            if preferred_unit and pkg_unit and preferred_unit.cluster_id == pkg_unit.cluster_id:
                return (1, pkg.name.lower())
        return (2, pkg.name.lower())
    
    sorted_packages = sorted(packages, key=sort_key)
    
    results = []
    for pkg in sorted_packages:
        unit = pkg.unit if pkg.unit_id else None
        location = unit.location if unit else None
        location_name = f"{location.city}, {location.state}" if location else ""
        
        results.append({
            "id": pkg.id,
            "name": pkg.name,
            "category": "package",
            "description": pkg.description or "",
            "location_name": location_name,
            "unit_id": pkg.unit_id,
            "designation": None,
            "is_sample": pkg.is_sample,
        })
    
    return results


def search_blogs(
    db: Session,
    search_terms: List[str],
) -> List[dict]:
    """Search blogs matching the given terms.
    
    Args:
        db: Database session.
        search_terms: List of terms to search for.
        
    Returns:
        List of blog dictionaries.
    """
    query = db.query(Blog)
    
    conditions = []
    for term in search_terms:
        term_pattern = f"%{term}%"
        conditions.append(
            or_(
                Blog.title.ilike(term_pattern),
                Blog.summary.ilike(term_pattern),
                Blog.topic.ilike(term_pattern),
            )
        )
    
    if conditions:
        query = query.filter(or_(*conditions))
    
    blogs = query.order_by(Blog.id).all()
    
    results = []
    for blog in blogs:
        results.append({
            "id": blog.id,
            "name": blog.title,
            "category": "blog",
            "description": blog.summary or "",
            "location_name": "",
            "unit_id": None,
            "designation": None,
            "is_sample": blog.is_sample,
        })
    
    return results


def search_videos(
    db: Session,
    search_terms: List[str],
) -> List[dict]:
    """Search videos matching the given terms.
    
    Args:
        db: Database session.
        search_terms: List of terms to search for.
        
    Returns:
        List of video dictionaries.
    """
    query = db.query(Video)
    
    conditions = []
    for term in search_terms:
        term_pattern = f"%{term}%"
        conditions.append(
            or_(
                Video.title.ilike(term_pattern),
                Video.summary.ilike(term_pattern),
                Video.topic.ilike(term_pattern),
            )
        )
    
    if conditions:
        query = query.filter(or_(*conditions))
    
    videos = query.order_by(Video.id).all()
    
    results = []
    for video in videos:
        results.append({
            "id": video.id,
            "name": video.title,
            "category": "video",
            "description": video.summary or "",
            "location_name": "",
            "unit_id": None,
            "designation": None,
            "is_sample": video.is_sample,
        })
    
    return results


def perform_search(
    db: Session,
    query: str,
    preferred_unit_id: Optional[int] = None,
    include_content: bool = True,
    user_id: Optional[int] = None,
) -> Tuple[Optional[int], dict, bool]:
    """Perform a comprehensive search across all catalog items.
    
    Args:
        db: Database session.
        query: Search query string.
        preferred_unit_id: User's preferred unit for location-aware ranking.
        include_content: Whether to include blogs and videos in results.
        user_id: Optional user ID for personalization and history.
        
    Returns:
        Tuple of (search_id, results_dict, sample_data_flag).
    """
    with SearchTimer():
        # Apply typo correction
        corrected_query = correct_typos(query)
        
        # Get search terms including semantic associations
        search_terms = get_search_terms(corrected_query)
        
        # Search each category
        doctors = search_doctors(db, search_terms, preferred_unit_id, user_id)
        specialties = search_specialties(db, search_terms)
        services = search_services(db, search_terms, preferred_unit_id)
        packages = search_packages(db, search_terms, preferred_unit_id)
        
        blogs = []
        videos = []
        if include_content:
            blogs = search_blogs(db, search_terms)
            videos = search_videos(db, search_terms)
        
        # Create search history record
        search_history = SearchHistory(
            user_id=user_id,
            query_text=query,
            preferred_unit_id=preferred_unit_id,
            is_sample=False,
        )
        db.add(search_history)
        db.commit()
        db.refresh(search_history)
        search_id = search_history.id
        
        # Determine if sample data is present
        all_results = doctors + specialties + services + packages + blogs + videos
        sample_data = any(item.get("is_sample", False) for item in all_results)
        
        # Emit metrics
        total_results = len(all_results)
        emit_search_count(query, total_results)
        
        results = {
            "doctors": doctors,
            "specialties": specialties,
            "services": services,
            "packages": packages,
            "blogs": blogs,
            "videos": videos,
        }
        
        return search_id, results, sample_data


def record_click(
    db: Session,
    search_id: int,
    user_id: int,
    entity_type: str,
    entity_id: int,
) -> ClickstreamEvent:
    """Record a result click for a search.
    
    Args:
        db: Database session.
        search_id: Search history ID.
        user_id: User ID.
        entity_type: Type of entity clicked.
        entity_id: ID of entity clicked.
        
    Returns:
        Created ClickstreamEvent record.
    """
    # Verify search belongs to user
    search = db.query(SearchHistory).filter(
        SearchHistory.id == search_id,
        SearchHistory.user_id == user_id,
    ).first()
    
    if not search:
        return None
    
    click_event = ClickstreamEvent(
        user_id=user_id,
        search_history_id=search_id,
        event_type="click",
        entity_type=entity_type,
        entity_id=entity_id,
        is_sample=False,
    )
    db.add(click_event)
    db.commit()
    db.refresh(click_event)
    
    # Emit click metric
    emit_click_metric(entity_type)
    
    return click_event
