import os
import logging
import pandas as pd
from typing import Dict, Any
from sqlalchemy import text
from src.datapipeline.storage.postgres import get_engine

logger = logging.getLogger(__name__)


class AnalyticsReporter:
    """
    Handles the generation of business intelligence reports.
    Executes optimized aggregations at the database level.
    """

    def __init__(self):
        try:
            self.engine = get_engine()
            self.export_dir = "data/exports/reports"
            os.makedirs(self.export_dir, exist_ok=True)
            logger.info("AnalyticsReporter initialized successfully.")
        except Exception as e:
            logger.error(f"Failed to initialize AnalyticsReporter: {e}")
            raise

    def generate_top_artists_report(self):
        """Generates a report of the most listened to artists."""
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
            df = pd.read_sql(query, self.engine)
            export_path = os.path.join(self.export_dir, "top_artists.csv")
            df.to_csv(export_path, index=False)
            logger.info(f"Top Artists report saved to {export_path}")
            return df
        except Exception as e:
            logger.error(f"Error generating top artists report: {e}")

    def generate_device_usage_report(self):
        """Generates a distribution report of devices used for streaming."""
        query = """
            SELECT 
                device_type, 
                COUNT(id) as usage_count
            FROM listen_events
            GROUP BY device_type
            ORDER BY usage_count DESC;
        """
        try:
            df = pd.read_sql(query, self.engine)
            # Calculate percentage in pandas for output
            df["usage_percentage"] = (
                df["usage_count"] / df["usage_count"].sum() * 100
            ).round(2)

            export_path = os.path.join(self.export_dir, "device_usage.json")
            df.to_json(export_path, orient="records", indent=4)
            logger.info(f"Device Usage report saved to {export_path}")
            return df
        except Exception as e:
            logger.error(f"Error generating device usage report: {e}")

    def generate_geographic_insights(self):
        """Generates streaming engagement metrics by country."""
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
            df = pd.read_sql(query, self.engine)
            export_path = os.path.join(self.export_dir, "geographic_insights.csv")
            df.to_csv(export_path, index=False)
            logger.info(f"Geographic Insights report saved to {export_path}")
            return df
        except Exception as e:
            logger.error(f"Error generating geographic insights: {e}")

    def run_all_reports(self):
        """Orchestrates the generation of all analytical reports."""
        logger.info("--- Starting Analytics Reporting Suite ---")
        self.generate_top_artists_report()
        self.generate_device_usage_report()
        self.generate_geographic_insights()
        logger.info("--- Analytics Reporting Suite Finished ---")


if __name__ == "__main__":
    from src.datapipeline.logging_config import setup_logging

    setup_logging()

    reporter = AnalyticsReporter()
    reporter.run_all_reports()
