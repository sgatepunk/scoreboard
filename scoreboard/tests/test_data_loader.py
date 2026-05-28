import pytest
import json
import os
import time
from gc_ingester.web.data_loader import DataLoader

@pytest.fixture
def mock_data_root(tmp_path):
    # Create a mock directory structure
    games_dir = tmp_path / "games" / "game-1"
    games_dir.mkdir(parents=True)
    
    # Create two files, one newer than the other
    file1 = games_dir / "1000.json"
    file1.write_text(json.dumps({"id": "game-1", "status": "old"}))
    # Set mtime to past
    os.utime(file1, (time.time() - 100, time.time() - 100))
    
    file2 = games_dir / "2000.json"
    file2.write_text(json.dumps({"id": "game-1", "status": "new"}))
    # Set mtime to now
    os.utime(file2, (time.time(), time.time()))
    
    # Create discovery dir
    disc_dir = tmp_path / "discovery" / "schedule"
    disc_dir.mkdir(parents=True)
    (disc_dir / "disc.json").write_text(json.dumps([{"id": "game-1"}, {"id": "game-2"}]))

    # Create teams dir
    teams_dir = tmp_path / "teams" / "team-1"
    teams_dir.mkdir(parents=True)
    (teams_dir / "team.json").write_text(json.dumps({"id": "team-1", "name": "Mock Team"}))
    
    return tmp_path

def test_data_loader_get_latest_file(mock_data_root):
    loader = DataLoader(data_root=str(mock_data_root))
    # Note: _get_latest_file uses mtime, so we might need to be careful.
    # But since we wrote them sequentially, they should have different mtimes.
    latest = loader._get_latest_file("games", "game-1")
    assert latest is not None
    assert latest.name == "2000.json"

def test_data_loader_get_game_details(mock_data_root):
    loader = DataLoader(data_root=str(mock_data_root))
    game = loader.get_game_details("game-1")
    assert game["status"] == "new"

def test_data_loader_list_teams(mock_data_root):
    loader = DataLoader(data_root=str(mock_data_root))
    teams = loader.list_teams()
    assert len(teams) == 1
    assert teams[0]["name"] == "Mock Team"

def test_data_loader_get_team_schedule(mock_data_root):
    loader = DataLoader(data_root=str(mock_data_root))
    schedule = loader.get_team_schedule("any")
    assert len(schedule) == 2
    assert schedule[0]["id"] == "game-1"
