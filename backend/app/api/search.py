from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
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
from app.models import User
from app.schemas.search import (
    ClickRequest,
    ClickResponse,
    SearchItem,
    SearchGroups,
    SearchResponse,
)
from app.api.auth import get_current_user, get_current_user_optional
from app.services.search import perform_search, record_click

router = APIRouter(prefix="/api", tags=["Search"])


@router.get("/search", response_model=SearchResponse)
def search(
    q: str = Query(..., min_length=1, max_length=500),
    preferred_unit_id: Optional[int] = Query(default=None),
    include_content: bool = Query(default=True),
    current_user: Optional[User] = Depends(get_current_user_optional),
    db: Session = Depends(get_db),
) -> SearchResponse:
    """Search catalog and sample content.
    
    Args:
        q: Search query string (1-500 characters).
        preferred_unit_id: Optional preferred unit for location-aware ranking.
        include_content: Whether to include blogs and videos in results.
        current_user: Optional authenticated user for personalization.
        db: Database session.
        
    Returns:
        SearchResponse with grouped results by category.
    """
    user_id = current_user.id if current_user else None
    
    search_id, results, sample_data = perform_search(
        db=db,
        query=q,
        preferred_unit_id=preferred_unit_id,
        include_content=include_content,
        user_id=user_id,
    )
    
    # Convert results to SearchItem format
    doctors = [
        SearchItem(
            id=item["id"],
            name=item["name"],
            category="doctor",
            description=item["description"],
            location_name=item["location_name"],
            unit_id=item["unit_id"],
            designation=item["designation"],
            is_sample=item["is_sample"],
        )
        for item in results["doctors"]
    ]
    
    specialties = [
        SearchItem(
            id=item["id"],
            name=item["name"],
            category="specialty",
            description=item["description"],
            location_name=item["location_name"],
            unit_id=item["unit_id"],
            designation=item["designation"],
            is_sample=item["is_sample"],
        )
        for item in results["specialties"]
    ]
    
    services = [
        SearchItem(
            id=item["id"],
            name=item["name"],
            category="service",
            description=item["description"],
            location_name=item["location_name"],
            unit_id=item["unit_id"],
            designation=item["designation"],
            is_sample=item["is_sample"],
        )
        for item in results["services"]
    ]
    
    packages = [
        SearchItem(
            id=item["id"],
            name=item["name"],
            category="package",
            description=item["description"],
            location_name=item["location_name"],
            unit_id=item["unit_id"],
            designation=item["designation"],
            is_sample=item["is_sample"],
        )
        for item in results["packages"]
    ]
    
    blogs = [
        SearchItem(
            id=item["id"],
            name=item["name"],
            category="blog",
            description=item["description"],
            location_name=item["location_name"],
            unit_id=item["unit_id"],
            designation=item["designation"],
            is_sample=item["is_sample"],
        )
        for item in results["blogs"]
    ]
    
    videos = [
        SearchItem(
            id=item["id"],
            name=item["name"],
            category="video",
            description=item["description"],
            location_name=item["location_name"],
            unit_id=item["unit_id"],
            designation=item["designation"],
            is_sample=item["is_sample"],
        )
        for item in results["videos"]
    ]
    
    groups = SearchGroups(
        doctors=doctors,
        specialties=specialties,
        services=services,
        packages=packages,
        blogs=blogs,
        videos=videos,
    )
    
    return SearchResponse(
        search_id=search_id,
        query=q,
        groups=groups,
        sample_data=sample_data,
    )


@router.post("/search/{search_id}/clicks", response_model=ClickResponse, status_code=status.HTTP_201_CREATED)
def record_search_click(
    search_id: int,
    request: ClickRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ClickResponse:
    """Record a result click for the authenticated user.
    
    Args:
        search_id: Search history ID.
        request: Click request with entity type and ID.
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        ClickResponse with recorded click event.
        
    Raises:
        HTTPException: 404 if search does not belong to user or does not exist.
    """
    click_event = record_click(
        db=db,
        search_id=search_id,
        user_id=current_user.id,
        entity_type=request.entity_type,
        entity_id=request.entity_id,
    )
    
    if not click_event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Search does not belong to this user or does not exist",
        )
    
    return ClickResponse(
        id=click_event.id,
        search_id=click_event.search_history_id,
        event_type="click",
        entity_type=click_event.entity_type,
        entity_id=click_event.entity_id,
    )
