from typing import List, Optional, Dict
from pydantic import BaseModel
from datetime import datetime


class NormalizedEvent(BaseModel):
    id: str
    title: str
    start_time: Optional[datetime]
    end_time: Optional[datetime]
    attendees: List[str] = []
    location: Optional[str]
    source: str


class MergedField(BaseModel):
    value: Optional[str]
    conflict: bool = False
    sources: Dict[str, Optional[str]]


class UnifiedEvent(BaseModel):
    id: str
    title: str
    start_time: Optional[datetime]
    location: MergedField
    attendees: List[str]
    sources: List[str]