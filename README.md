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
│   └── processing/
├── dags/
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
