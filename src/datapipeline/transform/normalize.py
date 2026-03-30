from typing import List, Dict, Any
from src.datapipeline.validation.models import ListenEvent


def normalize_events(events: List[ListenEvent]) -> List[Dict[str, Any]]:
    """
    Transforms validated Pydantic models into flat dictionaries
    ready for database insertion and analytics.
    """
    normalized_data = []
    for event in events:
        # Convert Pydantic object to dictionary safely
        # Note: Use .model_dump() for Pydantic V2, or .dict() for V1
        normalized_row = event.model_dump()

        # Example of a business normalization rule:
        # I Ensure all country names are properly capitalized
        if normalized_row.get("country"):
            normalized_row["country"] = str(normalized_row["country"]).title()

        # I Ensure datetimes are strictly strings for easier cross-platform saving
        # (Postgres/Parquet will parse them back seamlessly)
        normalized_row["listened_at"] = normalized_row["listened_at"].isoformat()
        if normalized_row["ingestion_timestamp"]:
            normalized_row["ingestion_timestamp"] = normalized_row[
                "ingestion_timestamp"
            ].isoformat()

        normalized_data.append(normalized_row)

    return normalized_data
