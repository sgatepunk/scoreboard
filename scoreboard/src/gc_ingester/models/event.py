from typing import Optional, Dict, Any
from pydantic import Field
from .base import GCBaseModel

class Event(GCBaseModel):
    sequence_id: int = Field(alias="sequenceId")
    event_type: str = Field(alias="type")
    description: Optional[str] = None
    payload: Dict[str, Any] = Field(default_factory=dict)
