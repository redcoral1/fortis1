from fastapi import APIRouter, Depends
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
from app.schemas.personalization import PreferencesResponse, PreferencesRequest
from app.api.auth import get_current_user
from app.services.personalization import get_user_preference

router = APIRouter(prefix="/api", tags=["Preferences"])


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
    from app.models import Preference
    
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
