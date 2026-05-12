import json
import os
from datetime import datetime
from pathlib import Path

def save_raw_json(data: dict, category: str, entity_id: str) -> str:
    """
    Saves JSON data to a partitioned directory structure.
    
    Path format: data/raw/{category}/{entity_id}/{timestamp}.json
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    base_dir = Path("data/raw") / category / entity_id
    base_dir.mkdir(parents=True, exist_ok=True)
    
    file_path = base_dir / f"{timestamp}.json"
    
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    return str(file_path)
