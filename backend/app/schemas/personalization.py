from pydantic import ConfigDict
from datetime import datetime
from typing import List, Literal, Optional

from pydantic import BaseModel, Field
from pydantic import field_validator as field_validator
# AGENTIC_SDLC_LENIENT_RESPONSE: output models take the database's values in
# the type they declare. Pydantic v2 refuses a date / number / UUID for a `str`
# field, 2.5 for an `int`, a timestamp for a `date`, JSON text for a list or a
# dict; PostgreSQL hands back Decimal and timezone-aware datetimes where SQLite
# did not. Each of those was a 500 on a GET. Request models are not touched.
def _agentic_lenient_value(cls, name, value):
    import datetime as _dt
    import decimal as _decimal
    import enum as _enum
    import json as _json
    import types as _types
    import typing as _typing
    import uuid as _uuid

    if value is None:
        return value
    field = getattr(cls, "model_fields", {}).get(name)
    if field is None:
        return value
    target = field.annotation
    if _typing.get_origin(target) in (_typing.Union, getattr(_types, "UnionType", None)):
        options = [a for a in _typing.get_args(target) if a is not type(None)]
        if len(options) != 1:
            return value
        target = options[0]
    origin = _typing.get_origin(target) or target
    try:
        if target is str and not isinstance(value, str):
            if isinstance(value, _enum.Enum):
                value = value.value
            if isinstance(value, (_dt.date, _dt.time)):
                return value.isoformat()
            if isinstance(value, (int, float, _decimal.Decimal, _uuid.UUID)) and not isinstance(value, bool):
                return str(value)
            return value
        if target is int and isinstance(value, (float, _decimal.Decimal)) and not isinstance(value, bool):
            return int(round(value))
        if target is _dt.date and isinstance(value, _dt.datetime):
            return value.date()
        if target is _dt.datetime and isinstance(value, _dt.date) and not isinstance(value, _dt.datetime):
            return _dt.datetime.combine(value, _dt.time())
        if origin in (list, tuple, set) and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, list) else value
        if origin is dict and isinstance(value, str):
            parsed = _json.loads(value)
            return parsed if isinstance(parsed, dict) else value
    except Exception:
        return value
    return value


class ConsentRequest(BaseModel):
    """Request body for updating user consent."""
    model_config = ConfigDict(from_attributes=True)
    personalization_allowed: bool
    notification_targeting_allowed: bool


class ConsentResponse(BaseModel):
    """Response for user consent status."""
    personalization_allowed: Optional[bool] = None
    notification_targeting_allowed: Optional[bool] = None
    updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class PreferencesRequest(BaseModel):
    """Request body for updating user preferences."""
    model_config = ConfigDict(from_attributes=True)
    preferred_unit_id: Optional[int] = Field(default=None)
    online_consultation_preferred: bool


class PreferencesResponse(BaseModel):
    """Response for user preferences."""
    preferred_unit_id: Optional[int] = None
    online_consultation_preferred: Optional[bool] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class RecommendationItem(BaseModel):
    """A recommendation item returned in home response."""
    id: Optional[int] = None
    entity_type: Optional[str] = None
    entity_id: Optional[int] = None
    title: Optional[str] = None
    reason: Optional[str] = None
    is_sample: Optional[bool] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class HealthTipItem(BaseModel):
    """Health tip item for home response."""
    id: Optional[int] = None
    title: Optional[str] = None
    body: Optional[str] = None
    topic: Optional[str] = None
    is_sample: Optional[bool] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SearchItemBrief(BaseModel):
    """Brief search item for recommendations and content lists."""
    model_config = ConfigDict(from_attributes=True)
    id: Optional[int] = None
    name: Optional[str] = None
    category: Optional[Literal["doctor", "specialty", "service", "package", "blog", "video"]] = None
    description: Optional[str] = None
    location_name: Optional[str] = None
    unit_id: Optional[int] = None
    designation: Optional[str] = None
    is_sample: Optional[bool] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class HomeResponse(BaseModel):
    """Response for home page content."""
    model_config = ConfigDict(from_attributes=True)
    personalization_enabled: Optional[bool] = None
    persona: Optional[str] = None
    recommendations: Optional[List[RecommendationItem]] = None
    blogs: Optional[List[SearchItemBrief]] = None
    videos: Optional[List[SearchItemBrief]] = None
    health_tips: Optional[List[HealthTipItem]] = None
    sample_data: Optional[bool] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class PersonalizationEventRequest(BaseModel):
    """Request body for recording a personalization event."""
    model_config = ConfigDict(from_attributes=True)
    event_type: Literal[
        "booking_incomplete",
        "booking_cancelled",
        "report_available",
        "online_consultation_preferred",
        "repeated_unit_use",
        "evaluate_lifecycle",
    ]
    booking_id: Optional[int] = Field(default=None)
    health_record_id: Optional[int] = Field(default=None)
    unit_id: Optional[int] = Field(default=None)


class NotificationItem(BaseModel):
    """A notification item."""
    id: Optional[int] = None
    category: Optional[str] = None
    message: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None
    is_sample: Optional[bool] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class PersonalizationEventResponse(BaseModel):
    """Response for personalization event processing."""
    model_config = ConfigDict(from_attributes=True)
    event_type: Optional[str] = None
    personalization_applied: Optional[bool] = None
    recommendations: Optional[List[RecommendationItem]] = None
    notification_candidates: Optional[List[NotificationItem]] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class NotificationsResponse(BaseModel):
    """Response for notifications list."""
    model_config = ConfigDict(from_attributes=True)
    items: Optional[List[NotificationItem]] = None
    total: Optional[int] = Field(None, ge=0)

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)
