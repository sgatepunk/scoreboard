import pandas as pd
from pathlib import Path
from typing import Union, List, Any
from pydantic import BaseModel

def export_to_csv(model: Union[BaseModel, List[BaseModel]], output_path: Union[str, Path]):
    """
    Exports a Pydantic model (or list of models) to a CSV file.
    Uses Pandas for flattening.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if isinstance(model, list):
        data = [m.model_dump() for m in model]
    else:
        data = [model.model_dump()]

    # Use json_normalize to flatten nested structures (like Game.score)
    df = pd.json_normalize(data)
    
    # Improve column names (e.g., score.team_score -> team_score)
    df.columns = [c.split('.')[-1] for c in df.columns]
    
    df.to_csv(output_path, index=False)
