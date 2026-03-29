import os
import shutil
import logging
import argparse
from typing import List, Dict, Any

from src.datapipeline.logging_config import setup_logging
from src.datapipeline.ingestion.detector import detect_file_type
from src.datapipeline.ingestion.csv_loader import load_csv
from src.datapipeline.ingestion.json_loader import load_json
from src.datapipeline.ingestion.excel_loader import load_excel
from src.datapipeline.ingestion.xml_loader import load_xml
from src.datapipeline.validation.validators import validate_data
from src.datapipeline.transform.normalize import normalize_events
from src.datapipeline.storage.postgres import insert_events
from src.datapipeline.storage.parquet_writer import export_to_parquet

# Setup logger
setup_logging()
logger = logging.getLogger(__name__)

# Directory paths
RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"


def get_loader(file_type: str):
    """Routes the file type to the correct loader function."""
    loaders = {"csv": load_csv, "json": load_json, "excel": load_excel, "xml": load_xml}
    return loaders.get(file_type)


def process_file(filepath: str, filename: str):
    """Processes a single file end-to-end."""
    logger.info(f"--- Processing {filename} ---")

    try:
        # 1. Detect
        file_type = detect_file_type(filepath)
        logger.info(f"Detected format: {file_type.upper()}")

        # 2. Extract
        loader_func = get_loader(file_type)
        if not loader_func:
            logger.warning(f"No loader available for {file_type}. Skipping.")
            return

        raw_data = loader_func(filepath)
        logger.info(f"Extracted {len(raw_data)} rows.")

        # 3. Validate
        valid_events, invalid_records = validate_data(raw_data, source_type=file_type)

        if not valid_events:
            logger.warning("No valid records found in file. Skipping storage.")
            return

        # 4. Transform / Normalize
        normalized_data = normalize_events(valid_events)

        # 5. Load (Storage)
        insert_events(normalized_data)
        export_to_parquet(normalized_data)

        # 6. Archive
        os.makedirs(PROCESSED_DIR, exist_ok=True)
        destination = os.path.join(PROCESSED_DIR, filename)
        shutil.move(filepath, destination)
        logger.info(f"Successfully moved {filename} to processed folder.\n")

    except Exception as e:
        logger.error(f"Pipeline failed for {filename}: {e}\n")


def run_pipeline():
    """Scans the raw directory and processes all files."""
    logger.info("Starting Data Pipeline...")

    if not os.path.exists(RAW_DIR):
        logger.error(f"Directory {RAW_DIR} does not exist.")
        return

    files = [f for f in os.listdir(RAW_DIR) if os.path.isfile(os.path.join(RAW_DIR, f))]

    if not files:
        logger.info("No files found in raw directory. Pipeline idle.")
        return

    for filename in files:
        filepath = os.path.join(RAW_DIR, filename)
        process_file(filepath, filename)

    logger.info("Pipeline execution finished.")


if __name__ == "__main__":
    run_pipeline()
