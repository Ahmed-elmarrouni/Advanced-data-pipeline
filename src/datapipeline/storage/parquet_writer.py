import os
import logging
import pandas as pd
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


def export_to_parquet(data: List[Dict[str, Any]], export_dir: str = "data/exports"):
    """Exports data to a Parquet file, partitioned by country."""
    if not data:
        logger.info("No data to export to Parquet.")
        return

    try:
        os.makedirs(export_dir, exist_ok=True)
        df = pd.DataFrame(data)

        # Write to partitioned parquet format (Bonus points)
        df.to_parquet(
            export_dir, engine="pyarrow", partition_cols=["country"], index=False
        )
        logger.info(
            f"Successfully exported {len(data)} rows to Parquet in {export_dir}."
        )
    except Exception as e:
        logger.error(f"Failed to export data to Parquet: {e}")
        raise
