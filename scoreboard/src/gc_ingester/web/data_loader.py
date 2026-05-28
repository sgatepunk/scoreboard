import json
import os
from pathlib import Path
from typing import List, Dict, Any, Optional

class DataLoader:
    def __init__(self, data_root: str = "data/raw"):
        self.data_root = Path(data_root)

    def _get_latest_file(self, category: str, entity_id: str) -> Optional[Path]:
        """Returns the path to the most recent JSON file for a given category/entity."""
        dir_path = self.data_root / category / entity_id
        if not dir_path.exists():
            return None
        
        files = list(dir_path.glob("*.json"))
        if not files:
            return None
        
        # Files are named timestamped, so sorting them gives the latest
        return max(files, key=os.path.getmtime)

    def _load_json(self, path: Path) -> Optional[Dict[str, Any]]:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading {path}: {e}")
            return None

    def list_teams(self) -> List[Dict[str, str]]:
        """Lists all teams found in discovery data."""
        teams: List[Dict[str, str]] = []
        discovery_dir = self.data_root / "discovery"
        if not discovery_dir.exists():
            return teams

        # We need to look into discovery/schedule to find team info
        # However, our current discovery saves everything under 'schedule' entity_id
        # We might need to adjust discovery to save under team_id if we want to list teams easily.
        # For now, let's look at all captured teams in general/teams
        teams_dir = self.data_root / "teams"
        if teams_dir.exists():
            for team_id_dir in teams_dir.iterdir():
                if team_id_dir.is_dir():
                    latest = self._get_latest_file("teams", team_id_dir.name)
                    if latest:
                        data = self._load_json(latest)
                        if data:
                            teams.append({
                                "id": data.get("id") or team_id_dir.name,
                                "name": data.get("name") or "Unknown Team"
                            })
        
        # Also check discovery files to see if we can extract team names/IDs
        # (This is a bit complex as discovery files contain lists of games)
        
        return teams

    def get_team_schedule(self, team_id: str) -> List[Dict[str, Any]]:
        """Returns the schedule for a team from discovery data."""
        # Current discovery saves to discovery/schedule/[timestamp].json
        # We search for games involving this team or just return the latest discovery
        latest = self._get_latest_file("discovery", "schedule")
        if not latest:
            return []
        
        data = self._load_json(latest)
        if isinstance(data, list):
            return data
        return data.get("events", []) if isinstance(data, dict) else []

    def get_game_details(self, game_id: str) -> Optional[Dict[str, Any]]:
        """Returns details for a specific game."""
        latest = self._get_latest_file("games", game_id)
        if not latest:
            return None
        return self._load_json(latest)
