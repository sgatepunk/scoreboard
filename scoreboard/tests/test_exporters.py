import pandas as pd
from gc_ingester.exporters.csv_exporter import export_to_csv
from gc_ingester.models.game import Game

def test_export_to_csv(tmp_path):
    output_file = tmp_path / "test.csv"
    game = Game(
        id="g1", 
        startTime="2024-05-20T18:00:00Z", 
        opponentName="Strikers", 
        homeAway="home", 
        status="final", 
        isScored=True,
        score={"teamScore": 5, "opponentScore": 2}
    )
    
    export_to_csv(game, output_file)
    
    assert output_file.exists()
    df = pd.read_csv(output_file)
    assert len(df) == 1
    assert df.iloc[0]["opponent_name"] == "Strikers"
    assert df.iloc[0]["team_score"] == 5
