# CogniStream: Developer Flow-State & Cognitive Load Analytics

## Project Overview

CogniStream is a developer analytics platform designed to analyze
developer activity, concentration patterns, interruptions, and
cognitive workload.

The platform aims to identify uninterrupted coding sessions,
context switching, and factors that may affect developer flow state.

## Project Objectives

- Collect developer activity data from different sources.
- Process and clean activity data.
- Store structured event data for analytics.
- Calculate developer flow-state metrics.
- Identify interruptions and context switching.
- Present insights through an interactive dashboard.

## Technology Stack

- Python
- Apache Airflow
- ClickHouse
- Polars
- SQL
- React
- Tremor.js
- FastAPI

## Project Structure

CogniStream/
├── src/
│   ├── ingestion/
│   ├── processing/
│   └── database/
├── airflow/
│   ├── dags/
│   ├── logs/
│   ├── plugins/
│   └── config/
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── tailwind.config.js
├── data/
│   ├── raw/
│   └── processed/
├── tests/
├── docs/
├── requirements.txt
└── README.md

## Development Status

Day 1: Project initialization and environment setup.

## Author

Sreehari

## Day 2 - Data Processing and Initial Analytics

Completed the initial data engineering and processing tasks.

### Work Completed

- Designed a common event schema for developer activities.
- Created a synthetic dataset containing 10 developer activity events.
- Included GitHub, Slack, and VS Code as data sources.
- Validated the dataset using Polars.
- Checked for missing values and duplicate event IDs.
- Converted event timestamps into datetime format.
- Sorted events chronologically.
- Generated activity metrics by event type and data source.

### Generated Files

- `docs/event_schema.md` - Common event schema documentation.
- `data/raw/developer_events.csv` - Synthetic raw activity data.
- `data/processed/cleaned_events.csv` - Cleaned activity data.
- `data/processed/events_by_type.csv` - Activity counts by type.
- `data/processed/events_by_source.csv` - Activity counts by source.

### Initial Dataset Results

- Total events: 10
- Unique developers: 2
- Data sources: 3
- Missing values: 0
- Unique event IDs: 10

### Processing Technologies

Python and Polars.

Note: The current dataset contains synthetic records for development and testing. It does not represent actual developer productivity measurements.


## Day 3 - ClickHouse Database Integration

### Work Completed
- Installed ClickHouse using Docker.
- Configured and started the ClickHouse server.
- Created the cognistream database.
- Created the developer_events table.
- Imported the cleaned developer activity CSV.
- Verified all 10 records in ClickHouse.
- Executed SQL queries to analyse events by source and event type.

### Database Configuration
- Database: cognistream
- Table: developer_events
- Deployment: Docker Desktop
- HTTP Port: 8123
- Native Port: 9000

### Initial Analytics Results
- Total events: 10
- GitHub events: 2
- Slack events: 2
- VSCode events: 6

### Development Status
Day 3: ClickHouse setup and initial data integration completed.


## Day 4 - Python and ClickHouse Integration

### Work Completed
- Installed the clickhouse-connect Python library.
- Added the new dependency to requirements.txt.
- Created a reusable ClickHouse database connection module.
- Successfully connected Python to ClickHouse.
- Retrieved developer activity records using Python.
- Executed SQL analytics directly through Python.

### Python Modules Created
- src/database/clickhouse_connection.py
- src/database/test_connection.py
- src/processing/fetch_events.py
- src/processing/clickhouse_metrics.py

### Analytics Results
- Total events: 10
- Unique developers: 2
- GitHub events: 2
- Slack events: 2
- VSCode events: 6

### Development Status
Day 4: Python and ClickHouse integration completed.

Note: The current dataset contains synthetic developer activity records for development and testing.

## Day 6 – Automated ClickHouse Loading with Airflow

### Work Completed

- Created a Python loader to load cleaned developer activity events into ClickHouse.
- Implemented duplicate checking using event IDs.
- Configured ClickHouse connectivity between Airflow and the host machine.
- Added clickhouse-connect to the custom Airflow Docker image.
- Integrated the loading script into the Airflow DAG.

### Airflow Pipeline

1. Validate developer events.
2. Clean developer events.
3. Load developer events into ClickHouse.

### Verification Results

- All three Airflow tasks completed successfully.
- Airflow worker connected successfully to ClickHouse.
- Verified 10 existing records in ClickHouse.
- Confirmed duplicate events were skipped.

### Development Status

Day 6: Automated Airflow and ClickHouse data loading completed.

Note: The current dataset contains synthetic developer activity records for development and testing.

## Day 7 – Mock API Data Ingestion with Airflow

### Work Completed

- Created mock GitHub event extraction using Python.
- Created mock Slack notification extraction.
- Created mock VS Code activity extraction.
- Standardized events from all three sources using a common event schema.
- Combined extracted JSON datasets into a single file.
- Converted combined JSON data into CSV format.
- Updated validation and cleaning scripts to process the newly ingested data.
- Integrated all ingestion and processing steps into the Airflow DAG.

### Airflow Pipeline

The updated `cognistream_data_pipeline` contains eight sequential tasks:

1. Extract GitHub events.
2. Extract Slack events.
3. Extract IDE events.
4. Combine ingested events.
5. Convert JSON to CSV.
6. Validate developer events.
7. Clean developer events.
8. Load developer events into ClickHouse.

### Verification Results

- GitHub mock events: 3.
- Slack mock events: 2.
- VS Code mock events: 3.
- Total newly ingested events: 8.
- All eight event IDs were unique.
- Airflow DAG execution completed successfully.
- Verified 18 total records in ClickHouse (10 original + 8 new events).

### Development Status

Day 7: Mock API ingestion and Airflow pipeline integration completed.

**Note:** The current extractors use simulated data rather than live external API connections. Automatic daily scheduling and fresh event generation remain future improvements.

## Day 8 – Frontend Analytics Dashboard Development

### Work Completed

- Initialized a React frontend using Vite.
- Integrated Tailwind CSS for styling.
- Installed Tremor components for dashboard visualizations.
- Added Remix Icon support.
- Created the CogniStream dashboard interface.
- Added metric cards to display developer activity summaries.
- Implemented a bar chart to visualize events by source.
- Implemented a donut chart to show source distribution.
- Added project branding and dashboard descriptions.
- Verified the frontend using a successful production build.

### Dashboard Features

- Total developer events summary.
- Number of developers.
- Number of connected activity sources.
- Total commit count.
- Recorded coding hours.
- Latest ingestion summary.
- Events by source visualization.
- Source distribution visualization.

### Frontend Technologies

- React 18
- Vite
- Tailwind CSS
- Tremor
- Remix Icons

### Development Status

Day 8: Frontend dashboard development and production build verification completed.

Day 9: FastAPI analytics endpoints and ClickHouse metrics integration completed.

Day 10: Integrated live API metrics into the React dashboard, added commit and coding-hour KPIs, corrected the six-card layout, and verified the production build.

**Note:** The dashboard retrieves analytics from the FastAPI backend, which queries the ClickHouse database. The project currently uses synthetic developer activity data.