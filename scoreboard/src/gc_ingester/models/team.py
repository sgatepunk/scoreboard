from typing import List, Optional
from pydantic import Field
from .base import GCBaseModel

class Player(GCBaseModel):
    player_id: str = Field(alias="id")
    first_name: Optional[str] = Field(None, alias="firstName")
    last_name: Optional[str] = Field(None, alias="lastName")
    jersey_number: Optional[str] = Field(None, alias="jerseyNumber")

class Team(GCBaseModel):
    team_id: str = Field(alias="id")
    name: str
    roster: List[Player] = Field(default_factory=list)
