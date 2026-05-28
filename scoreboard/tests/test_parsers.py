from gc_ingester.parsers.transformer import GameTransformer, TeamTransformer, EventTransformer
from gc_ingester.models.game import Game
from gc_ingester.models.team import Team
from gc_ingester.models.event import Event

def test_game_transformer():
    transformer = GameTransformer()
    raw_data = {
        "id": "game-123",
        "startTime": "2024-05-20T18:00:00Z",
        "opponentName": "Strikers",
        "homeAway": "home",
        "status": "scheduled",
        "isScored": False
    }
    game = transformer.transform(raw_data)
    assert isinstance(game, Game)
    assert game.game_id == "game-123"

def test_team_transformer():
    transformer = TeamTransformer()
    raw_data = {"id": "team-456", "name": "Eagles"}
    team = transformer.transform(raw_data)
    assert isinstance(team, Team)
    assert team.name == "Eagles"

def test_event_transformer():
    transformer = EventTransformer()
    raw_data = {"sequenceId": 42, "type": "substitution"}
    event = transformer.transform(raw_data)
    assert isinstance(event, Event)
    assert event.sequence_id == 42
