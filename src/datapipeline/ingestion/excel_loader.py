import pandas as pd
from typing import List, Dict, Any


def load_excel(filepath: str) -> List[Dict[str, Any]]:
    """Loads an Excel file and returns a list of dictionaries."""
    try:
        # We use pandas because it handles Excel dates and types very cleanly
        df = pd.read_excel(filepath)
        return df.to_dict(orient="records")
    except Exception as e:
        raise Exception(f"Failed to load Excel {filepath}: {e}")
