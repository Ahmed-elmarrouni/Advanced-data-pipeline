import json
from typing import List, Dict, Any


def load_json(filepath: str) -> List[Dict[str, Any]]:
    """Loads a JSON file and returns a list of dictionaries."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            # Ensure the output is always a list, even if the JSON is a single object
            if isinstance(data, dict):
                return [data]
            return data
    except Exception as e:
        raise Exception(f"Failed to load JSON {filepath}: {e}")
