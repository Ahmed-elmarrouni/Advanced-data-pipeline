# Advanced Data Pipeline: Music Streaming Service

**Author:** Ahmed El Marrouni
**Institution:** Ynov Campus (Bachelor Data & AI Engineering)

## Overview

This is my final project for the Advanced Python course. I built a complete, end-to-end data pipeline.
I chose to base my project on a music streaming service. The goal of this project is to ingest this streaming music data from different file formats, clean and validate it, store it in a relational database, generate business reports, and expose those metrics through a web API.

## Step-by-Step Architecture

### 1. Environment and Database Setup

First, I organized my project structure into specific modules (`ingestion`, `validation`, `transform`, `storage`, `analytics`, `api`). I created a Python virtual environment to manage my dependencies safely. I also wrote a `docker-compose.yml` file to spin up a local PostgreSQL database and a `seed.sql` script to create my `listen_events` table automatically when the container starts.

### 2. Data Ingestion

I needed to handle heterogeneous data sources, so I created specific loader functions for four different file types.

- **Functions created:** `load_csv()`, `load_json()`, `load_excel()`, and `load_xml()`.
- I also created a `detect_file_type()` function that checks the file extension and automatically routes the file to the correct loader. All loaders return the data in a standard list of dictionaries.

### 3. Data Validation and Normalization

To make sure the incoming data is clean and reliable, I used Pydantic.

- **Model:** I created a `ListenEvent` model that strictly defines the expected data types and business rules (for example, the listen duration must be a positive number, and the percentage must be between 0 and 100).
- **Date Parsing:** Because some of my raw data had messy date formats (like `1/3/2026`), I wrote a custom `@field_validator` using Pandas to intercept and fix these dates before Pydantic evaluates them.
- **Error Handling:** In my `validate_data()` function, if a row is invalid, the script catches the `ValidationError`, logs the specific issue, and skips that row without crashing the entire pipeline.
- **Normalization:** The `normalize_events()` function converts the validated Pydantic objects back into flat dictionaries and applies business rules, like capitalizing country names.

### 4. Storage and Export

Once the data is clean, it needs to be saved.

- **PostgreSQL:** I used SQLAlchemy to connect to the database and the `insert_events()` function to bulk-insert the validated records.
- **Parquet Export:** To support Data Science teams, I created the `export_to_parquet()` function. It uses PyArrow to export the data into the highly optimized Parquet format, partitioned by country for faster querying.

### 5. Orchestration

I built a command-line interface (`cli.py`) to act as the brain of the pipeline. The `run_pipeline()` function scans the `data/raw` folder. For each file, it detects the type, extracts the data, validates it, saves it to the database and Parquet, and finally moves the processed file into the `data/processed` folder so it does not get ingested twice.

### 6. Analytics Reports

Instead of loading all data into memory, I wrote optimized SQL queries to do the heavy lifting inside the database. The `AnalyticsReporter` class generates three main reports:

1. `generate_top_artists_report()`: Exports a CSV of the most listened-to artists.
2. `generate_device_usage_report()`: Exports a JSON file showing the distribution of streaming devices.
3. `generate_geographic_insights()`: Exports a CSV with unique users and average listen times per country.

### 7. The API

To share my analytics with other applications, I built a web API using FastAPI (`main.py`). It connects directly to the PostgreSQL database and serves the data through these endpoints:

- `GET /`: A simple health check.
- `GET /metrics/top-artists`: Returns the top artists data.
- `GET /metrics/devices`: Returns the device usage distribution.
- `GET /metrics/geographic`: Returns the geographic engagement metrics.

### 8. Testing

I wrote a comprehensive test suite using `pytest`. I tested the validation logic (ensuring bad data fails), the individual file loaders, the transformation rules, and the API endpoints (using `TestClient`).

---

## Libraries Used

I explicitly defined my dependencies in `requirements.txt`. Here is what I used and why:

- **pandas:** For efficient data manipulation, reading Excel/CSV files, and fixing messy date formats.
- **pydantic:** For strict data validation and enforcing the canonical schema.
- **sqlalchemy & psycopg2-binary:** To manage the connection and queries to the PostgreSQL database.
- **fastapi & uvicorn:** To build and run the high-performance web API.
- **pyarrow:** The engine used by Pandas to write partitioned Parquet files.
- **pytest & httpx:** For running the automated test suite and simulating API requests.
- **openpyxl:** To allow Pandas to read Excel (`.xlsx`) files.
- **lxml:** For parsing XML files safely.
- **python-dotenv:** To securely load database credentials from my `.env` file.

---

## How to Run the Project

**1. Start the database:**

```bash
docker compose up -d
```

**2. Activate the virtual environment and install dependencies:**

```bash
source venv/bin/activate
pip install -r requirements.txt
```

**3. Run the main data pipeline:**
This will process all files in `data/raw`.

```bash
python -m src.datapipeline.cli
```

**4. Generate the analytics reports:**
This will create CSV and JSON reports in `data/exports/reports`.

```bash
python -m src.datapipeline.analytics.reports
```

**5. Start the API server:**

```bash
uvicorn src.datapipeline.api.main:app --reload
```

You can then view the interactive API documentation by opening your browser and going to `http://127.0.0.1:8000/docs`.

**6. Run the tests:**

```bash
python -m pytest
```

**1. Start the entire infrastructure:**
This command will start the database, run the data ingestion pipeline, generate the reports, start the FastAPI server, and host the frontend dashboard automatically.

```bash
docker-compose up --build -d
```

2. View the Dashboard (Frontend):
   Open your browser and go to:

http://localhost:8081

3. View the API Documentation (Backend):
   Open your browser and go to:

http://localhost:8001/docs

4. Run the automated tests:
   If you want to run the test suite inside the container:

```Bash
docker exec -it pipeline_api pytest
```

## Dashboard Previews

Here are some visual previews of the frontend analytics dashboard built on top of the FastAPI backend. It fetches data dynamically and renders it using Chart.js.

**Dashboard Overview**
![Dashboard Overview](images/Dashboard_UI.png)

**Top Artists by Listen Time**
![Top Artists](images/Top%20Artists%20by%20Listen%20Time.png)

**Device Usage Distribution**
![Device Usage](images/Device%20Usage%20Distribution.png)

**Geographic Insights**
![Geographic Insights](images/Geographic%20Insights.png)

**Docs**
![document](images/docs.png)
