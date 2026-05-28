from gc_ingester.models.game import Game, Score
from gc_ingester.models.team import Team
from gc_ingester.models.event import Event
from datetime import datetime

def test_game_model_parsing():
    raw_data = {
        "id": "game-123",
        "startTime": "2024-05-20T18:00:00Z",
        "opponentName": "Strikers",
        "homeAway": "home",
        "status": "scheduled",
        "isScored": True,
        "score": {
            "teamScore": 5,
            "opponentScore": 2
        }
    }
    game = Game.model_validate(raw_data)
    assert game.game_id == "game-123"
    assert game.opponent_name == "Strikers"
    assert game.score.team_score == 5
    assert isinstance(game.start_time, datetime)

def test_game_model_optional_score():
    raw_data = {
        "id": "game-456",
        "startTime": "2024-05-21T18:00:00Z",
        "opponentName": "Blazers",
        "homeAway": "away",
        "status": "upcoming",
        "isScored": False
    }
    game = Game.model_validate(raw_data)
    assert game.score is None
    assert game.is_scored is False

def test_score_model():
    raw_data = {"teamScore": 10, "opponentScore": 0}
    score = Score.model_validate(raw_data)
    assert score.team_score == 10
    assert score.opponent_score == 0

def test_team_model():
    raw_data = {
        "id": "team-999",
        "name": "Warriors",
        "roster": [
            {"id": "p1", "firstName": "John", "lastName": "Doe", "jerseyNumber": "10"},
            {"id": "p2", "firstName": "Jane", "lastName": "Smith"}
        ]
    }
    team = Team.model_validate(raw_data)
    assert team.team_id == "team-999"
    assert team.name == "Warriors"
    assert len(team.roster) == 2
    assert team.roster[0].first_name == "John"
    assert team.roster[1].jersey_number is None

def test_event_model():
    raw_data = {
        "sequenceId": 1,
        "type": "pitch",
        "description": "Fastball, strike",
        "payload": {"speed": 65}
    }
    event = Event.model_validate(raw_data)
    assert event.sequence_id == 1
    assert event.event_type == "pitch"
    assert event.payload["speed"] == 65
