import pandas as pd
from typing import List, Dict, Any


def load_csv(filepath: str) -> List[Dict[str, Any]]:
    """Loads a CSV file and returns a list of dictionaries."""
    try:
        df = pd.read_csv(filepath)
        return df.to_dict(orient="records")
    except Exception as e:
        raise Exception(f"Failed to load CSV {filepath}: {e}")
