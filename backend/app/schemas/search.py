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


class SearchItem(BaseModel):
    """A search result item."""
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


class SearchGroups(BaseModel):
    """Grouped search results by category."""
    model_config = ConfigDict(from_attributes=True)
    doctors: Optional[List[SearchItem]] = Field(default_factory=list)
    specialties: Optional[List[SearchItem]] = Field(default_factory=list)
    services: Optional[List[SearchItem]] = Field(default_factory=list)
    packages: Optional[List[SearchItem]] = Field(default_factory=list)
    blogs: Optional[List[SearchItem]] = Field(default_factory=list)
    videos: Optional[List[SearchItem]] = Field(default_factory=list)

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class SearchResponse(BaseModel):
    """Response for search endpoint."""
    model_config = ConfigDict(from_attributes=True)
    search_id: Optional[int] = None
    query: Optional[str] = None
    groups: Optional[SearchGroups] = None
    sample_data: Optional[bool] = None

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)


class ClickRequest(BaseModel):
    """Request body for recording a result click."""
    model_config = ConfigDict(from_attributes=True)
    entity_type: Literal["doctor", "specialty", "service", "package", "blog", "video"]
    entity_id: int = Field(..., ge=1)


class ClickResponse(BaseModel):
    """Response for recorded click event."""
    id: Optional[int] = None
    search_id: Optional[int] = None
    event_type: Optional[Literal["click"]] = None
    entity_type: Optional[str] = None
    entity_id: Optional[int] = None

    model_config = {"from_attributes": True}

    @field_validator("*", mode="before")
    @classmethod
    def _agentic_lenient(cls, value, info):
        return _agentic_lenient_value(cls, info.field_name, value)
