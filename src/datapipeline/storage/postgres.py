import os
import logging
import pandas as pd
from sqlalchemy import create_engine
from typing import List, Dict, Any
from dotenv import load_dotenv

# Load the .env file so os.getenv can find your credentials
load_dotenv()

logger = logging.getLogger(__name__)


def get_engine():
    """Creates and returns the SQLAlchemy engine."""
    user = os.getenv("POSTGRES_USER", "admin")
    password = os.getenv("POSTGRES_PASSWORD", "admin")
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5433")
    db = os.getenv("POSTGRES_DB", "dataplatform")

    conn_str = f"postgresql://{user}:{password}@{host}:{port}/{db}"
    return create_engine(conn_str)


def insert_events(data: List[Dict[str, Any]]):
    """Inserts a list of dictionaries into the PostgreSQL database."""
    if not data:
        logger.info("No data to insert into PostgreSQL.")
        return

    try:
        engine = get_engine()
        df = pd.DataFrame(data)
        # bulk insert using pandas to sql
        df.to_sql("listen_events", engine, if_exists="append", index=False)
        logger.info(f"Successfully inserted {len(data)} rows into PostgreSQL.")
    except Exception as e:
        logger.error(f"Failed to insert data into PostgreSQL: {e}")
        raise
