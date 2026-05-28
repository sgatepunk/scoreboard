import pytest
from gc_ingester.interceptor import extract_metadata

@pytest.mark.parametrize("url,expected_category,expected_entity_id", [
    ("https://api.team-manager.gc.com/games/123-abc/stats", "games", "123-abc"),
    ("https://api.team-manager.gc.com/teams/team-456/roster", "teams", "team-456"),
    ("https://api.team-manager.gc.com/players/p-789/details", "players", "p-789"),
    ("https://api.example.com/other", "general", "unknown"),
    ("https://web.gc.com/games/xyz/pbp", "games", "xyz"),
])
def test_extract_metadata(url, expected_category, expected_entity_id):
    category, entity_id = extract_metadata(url)
    assert category == expected_category
    assert entity_id == expected_entity_id
