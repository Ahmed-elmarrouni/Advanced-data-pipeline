from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional
import pandas as pd


class ListenEvent(BaseModel):
    user_id: str = Field(..., description="Unique user identifier")
    month_bucket: str
    listened_at: datetime
    track_id: str
    track_name: str
    artist_name: str
    duration_seconds: int = Field(..., gt=0, description="Duration must be positive")
    percentage_listened: float = Field(
        ..., ge=0, le=100, description="Must be between 0 and 100"
    )
    device_type: str
    country: str

    # Metadata for the pipeline
    source_type: Optional[str] = "unknown"
    ingestion_timestamp: Optional[datetime] = None

    @field_validator("listened_at", mode="before")
    @classmethod
    def parse_dates(cls, value):
        """Intercepts messy date strings and converts them to valid datetimes before validation."""
        if isinstance(value, str):
            # pd.to_datetime is incredibly smart and will fix '1/3/2026' automatically
            return pd.to_datetime(value).to_pydatetime()
        return value
