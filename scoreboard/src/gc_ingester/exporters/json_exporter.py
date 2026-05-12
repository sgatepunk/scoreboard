import json
from pathlib import Path
from typing import Union
from pydantic import BaseModel

def export_to_json(model: BaseModel, output_path: Union[str, Path]):
    """
    Exports a Pydantic model to a structured JSON file.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w") as f:
        # Use model_dump_json for structured Pydantic export
        f.write(model.model_dump_json(indent=2))
