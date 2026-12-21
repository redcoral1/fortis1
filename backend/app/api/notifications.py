from typing import List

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
from app.models import User, Notification
from app.schemas.personalization import (
    NotificationItem,
    NotificationsResponse,
)
from app.api.auth import get_current_user

router = APIRouter(prefix="/api", tags=["Notifications"])


@router.get("/notifications", response_model=NotificationsResponse)
def get_notifications(
    limit: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> NotificationsResponse:
    """List the authenticated user's notification history and candidates.
    
    Args:
        limit: Maximum number of notifications to return (1-100).
        current_user: Authenticated user.
        db: Database session.
        
    Returns:
        NotificationsResponse with items and total count.
    """
    from app.services.personalization import get_user_notifications
    
    notifications, total = get_user_notifications(db, current_user.id, limit)
    
    items = [
        NotificationItem(
            id=n.id,
            category=n.category,
            message=n.message,
            status=n.status,
            created_at=n.created_at,
            is_sample=n.is_sample,
        )
        for n in notifications
    ]
    
    return NotificationsResponse(items=items, total=total)
