import json
from pathlib import Path
from typing import Dict, Any, Union
from .transformer import GameTransformer, TeamTransformer, EventTransformer
from ..models.game import Game
from ..models.team import Team
from ..models.event import Event

class ParserFactory:
    @staticmethod
    def detect_type(data: Dict[str, Any]) -> str:
        if "startTime" in data or "isScored" in data:
            return "game"
        if "roster" in data:
            return "team"
        if "sequenceId" in data:
            return "event"
        return "unknown"

    @classmethod
    def parse_file(cls, file_path: Union[str, Path]) -> Union[Game, Team, Event]:
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        data_type = cls.detect_type(data)
        
        if data_type == "game":
            return GameTransformer().transform(data)
        elif data_type == "team":
            return TeamTransformer().transform(data)
        elif data_type == "event":
            return EventTransformer().transform(data)
        else:
            raise ValueError(f"Unknown data type for file: {file_path}")
