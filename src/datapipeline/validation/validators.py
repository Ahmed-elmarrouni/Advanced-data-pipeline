import logging
from pydantic import ValidationError
from typing import List, Dict, Any, Tuple
from .models import ListenEvent
from datetime import datetime, timezone

logger = logging.getLogger(__name__)


def validate_data(
    raw_data: List[Dict[str, Any]], source_type: str
) -> Tuple[List[ListenEvent], List[Dict[str, Any]]]:
    """
    Validates raw data against the ListenEvent model.
    Returns (valid_records, invalid_records).
    """
    valid_records = []
    invalid_records = []
    ingestion_time = datetime.now(timezone.utc)

    for i, row in enumerate(raw_data):
        try:
            # I Inject metadata before validation
            row["source_type"] = source_type
            row["ingestion_timestamp"] = ingestion_time

            # I Attempt to validate and create the Pydantic model
            valid_event = ListenEvent(**row)
            valid_records.append(valid_event)

        except ValidationError as e:
            # I Isolate and log the invalid line without crashing the pipeline
            logger.warning(f"Validation error in {source_type} at row {i}: {e}")
            invalid_records.append({"row_index": i, "raw_data": row, "error": str(e)})
        except Exception as e:
            logger.error(f"Unexpected error at row {i}: {e}")
            invalid_records.append({"row_index": i, "raw_data": row, "error": str(e)})

    logger.info(
        f"Validation complete for {source_type}: {len(valid_records)} valid, {len(invalid_records)} invalid."
    )
    return valid_records, invalid_records
