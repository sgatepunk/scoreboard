import pytest
from fastapi.testclient import TestClient
from gc_ingester.web.app import app

client = TestClient(app)

@pytest.fixture
def mock_loader(mocker):
    # Mock the DataLoader instance in app.py
    return mocker.patch("gc_ingester.web.app.loader")

def test_api_list_teams(mock_loader):
    mock_loader.list_teams.return_value = [{"id": "t1", "name": "Team 1"}]
    response = client.get("/api/teams")
    assert response.status_code == 200
    assert response.json() == [{"id": "t1", "name": "Team 1"}]

def test_api_team_schedule(mock_loader):
    mock_loader.get_team_schedule.return_value = [{"id": "g1", "opponent": "Op"}]
    response = client.get("/api/teams/t1/schedule")
    assert response.status_code == 200
    assert response.json()[0]["id"] == "g1"

def test_api_team_schedule_not_found(mock_loader):
    mock_loader.get_team_schedule.return_value = []
    response = client.get("/api/teams/unknown/schedule")
    assert response.status_code == 404

def test_api_game_details(mock_loader):
    mock_loader.get_game_details.return_value = {"id": "g1", "status": "final"}
    response = client.get("/api/games/g1")
    assert response.status_code == 200
    assert response.json()["status"] == "final"

def test_api_game_details_not_found(mock_loader):
    mock_loader.get_game_details.return_value = None
    mock_loader.get_team_schedule.return_value = []
    response = client.get("/api/games/unknown")
    assert response.status_code == 404

def test_web_index(mock_loader):
    mock_loader.list_teams.return_value = [{"id": "t1", "name": "Team 1"}]
    response = client.get("/")
    assert response.status_code == 200
    assert "Team 1" in response.text
