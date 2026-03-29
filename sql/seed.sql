CREATE TABLE
    IF NOT EXISTS listen_events (
        id SERIAL PRIMARY KEY,
        user_id VARCHAR(255) NOT NULL,
        month_bucket VARCHAR(50) NOT NULL,
        listened_at TIMESTAMP NOT NULL,
        track_id VARCHAR(255) NOT NULL,
        track_name VARCHAR(255) NOT NULL,
        artist_name VARCHAR(255) NOT NULL,
        duration_seconds INT NOT NULL,
        percentage_listened NUMERIC(5, 2) NOT NULL,
        device_type VARCHAR(50),
        country VARCHAR(100),
        source_type VARCHAR(50),
        ingestion_timestamp TIMESTAMP
    );