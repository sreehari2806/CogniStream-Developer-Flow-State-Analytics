# CogniStream – Mock API Data Ingestion

## 1. Overview

CogniStream uses mock data extractors to simulate developer activity from GitHub, Slack, and Visual Studio Code (VS Code).

The purpose of this module is to collect activity events from multiple sources, transform them into a common event structure, and prepare them for analytics.

**Note:** These are simulated API responses. No live GitHub, Slack, or VS Code API connections are currently configured.

## 2. Data Sources

### GitHub
- Simulates repository activity.
- Captures push and pull request events.
- Maps repository activity into standardized developer events.

### Slack
- Simulates developer notifications.
- Captures messages and notification-related activity.
- Maps the activity into standardized events.

### Visual Studio Code (IDE)
- Simulates coding activity.
- Captures coding and context-switch events.
- Represents IDE activity in the common event structure.

## 3. Extraction Scripts

| Script | Responsibility |
|---|---|
| `github_extractor.py` | Extracts mock GitHub events |
| `slack_extractor.py` | Extracts mock Slack events |
| `ide_extractor.py` | Extracts mock IDE events |
| `combined_ingestion.py` | Combines events from all sources |

Each extractor saves its output as a JSON file in `data/raw/`.

## 4. Data Processing Workflow

1. Extract mock events from GitHub, Slack, and VS Code.
2. Save individual source datasets as JSON files.
3. Combine all extracted events into `combined_events.json`.
4. Convert the combined JSON dataset into CSV format.
5. Validate the standardized event records.
6. Clean and prepare the dataset.
7. Load the processed records into ClickHouse.

## 5. Standard Event Schema

All extracted events follow the CogniStream event schema:

- `event_id`
- `developer_id`
- `event_timestamp`
- `source`
- `event_type`
- `repository`
- `event_metadata`

This common structure allows activity from different sources to be processed consistently.

## 6. Airflow Integration

The ingestion and processing workflow is integrated into the `cognistream_data_pipeline` Airflow DAG.

The DAG contains eight sequential tasks:

1. `extract_github_events`
2. `extract_slack_events`
3. `extract_ide_events`
4. `combine_ingested_events`
5. `convert_json_to_csv`
6. `validate_developer_events`
7. `clean_developer_events`
8. `load_developer_events`

The complete pipeline was manually triggered and completed successfully.

## 7. Validation Results

The mock ingestion test produced:

| Source | Events |
|---|---:|
| GitHub | 3 |
| Slack | 2 |
| VS Code | 3 |
| **Total** | **8** |

All eight event IDs were unique in the combined dataset.

The eight newly ingested events were loaded into ClickHouse alongside the original ten records, resulting in 18 total records.

## 8. Future Improvements

- Replace simulated responses with real API integrations.
- Implement secure API authentication.
- Generate fresh event IDs and timestamps for recurring ingestion.
- Configure automatic daily Airflow scheduling.
- Expand the dataset to support more detailed flow-state and cognitive-load analytics.