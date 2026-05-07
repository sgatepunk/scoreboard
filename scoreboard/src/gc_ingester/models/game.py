from typing import Optional
from datetime import datetime
from pydantic import Field
from .base import GCBaseModel

class Score(GCBaseModel):
    team_score: int = Field(alias="teamScore")
    opponent_score: int = Field(alias="opponentScore")

class Game(GCBaseModel):
    game_id: str = Field(alias="id")
    start_time: datetime = Field(alias="startTime")
    opponent_name: str = Field(alias="opponentName")
    home_away: str = Field(alias="homeAway")
    status: str
    score: Optional[Score] = None
    is_scored: bool = Field(alias="isScored")
