from fastapi import FastAPI, HTTPException
import pandas as pd
import logging
from src.datapipeline.storage.postgres import get_engine
from fastapi.middleware.cors import CORSMiddleware

# Setup logging
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Data Platform API",
    description="API to serve streaming analytics metrics.",
    version="1.0.0",
)

# I Added this block to allow my FE to fetch data
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global database engine
try:
    engine = get_engine()
except Exception as e:
    logger.error(f"Failed to connect to database for API: {e}")
    engine = None


@app.get("/", tags=["Health"])
def read_root():
    """Health check endpoint."""
    return {
        "status": "success",
        "message": "Welcome to the Data Platform API. Visit /docs for the interactive documentation.",
    }


@app.get("/metrics/top-artists", tags=["Analytics"])
def get_top_artists():
    """Returns the top 10 artists based on total listen time."""
    if engine is None:
        raise HTTPException(status_code=500, detail="Database connection failed.")

    query = """
        SELECT 
            artist_name, 
            COUNT(id) as total_streams,
            SUM(duration_seconds) as total_listen_time_seconds,
            ROUND(AVG(percentage_listened), 2) as avg_completion_rate
        FROM listen_events
        GROUP BY artist_name
        ORDER BY total_listen_time_seconds DESC
        LIMIT 100;
    """
    try:
        df = pd.read_sql(query, engine)
        return df.to_dict(orient="records")
    except Exception as e:
        logger.error(f"API Error fetching top artists: {e}")
        raise HTTPException(
            status_code=500, detail="Internal server error while executing query."
        )


@app.get("/metrics/devices", tags=["Analytics"])
def get_device_usage():
    """Returns the distribution of streaming devices."""
    if engine is None:
        raise HTTPException(status_code=500, detail="Database connection failed.")

    query = """
        SELECT 
            device_type, 
            COUNT(id) as usage_count
        FROM listen_events
        GROUP BY device_type
        ORDER BY usage_count DESC;
    """
    try:
        df = pd.read_sql(query, engine)
        df["usage_percentage"] = (
            df["usage_count"] / df["usage_count"].sum() * 100
        ).round(2)
        return df.to_dict(orient="records")
    except Exception as e:
        logger.error(f"API Error fetching device usage: {e}")
        raise HTTPException(
            status_code=500, detail="Internal server error while executing query."
        )


@app.get("/metrics/geographic", tags=["Analytics"])
def get_geographic_insights():
    """Returns streaming engagement metrics grouped by country."""
    if engine is None:
        raise HTTPException(status_code=500, detail="Database connection failed.")

    query = """
        SELECT 
            country, 
            COUNT(DISTINCT user_id) as unique_users,
            COUNT(id) as total_streams,
            ROUND(AVG(duration_seconds), 2) as avg_listen_duration
        FROM listen_events
        GROUP BY country
        ORDER BY total_streams DESC;
    """
    try:
        df = pd.read_sql(query, engine)
        return df.to_dict(orient="records")
    except Exception as e:
        logger.error(f"API Error fetching geographic insights: {e}")
        raise HTTPException(
            status_code=500, detail="Internal server error while executing query."
        )
